from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from rank_bm25 import BM25Okapi

from langchain_ollama import OllamaLLM

from sentence_transformers import CrossEncoder

from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

import numpy as np

def ask_ai(query):
    
    # =========================
    # 1. LOAD PDF
    # =========================

    loader = PyPDFLoader("bedrock.pdf")

    documents = loader.load()

    # TEMP LIMIT FOR TESTING
    documents = documents[:200]

    print("\nPDF Loaded Successfully")
    print(f"Total Pages: {len(documents)}")


    # =========================
    # 2. SPLIT INTO CHUNKS
    # =========================

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)

    print(f"\nTotal Chunks Created: {len(chunks)}")


    # =========================
    # 3. EMBEDDINGS
    # =========================

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("\nEmbedding Model Ready")


    # =========================
    # 4. RERANKER
    # =========================

    reranker = CrossEncoder(
        "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )

    print("\nReranker Ready")


    # =========================
    # 5. VECTOR DATABASE
    # =========================

    vectorstore = FAISS.from_documents(
        chunks,
        embedding_model
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    print("\nFAISS Retriever Ready")


    # =========================
    # 6. BM25 SETUP
    # =========================

    chunk_texts = [doc.page_content for doc in chunks]

    tokenized_chunks = [
        chunk.split(" ")
        for chunk in chunk_texts
    ]

    bm25 = BM25Okapi(tokenized_chunks)

    print("\nBM25 Ready")


    # =========================
    # 7. LLM
    # =========================

    llm = OllamaLLM(model="llama3")

    print("\nLLM Ready")


    # =========================
    # 8. PII DETECTOR
    # =========================

    analyzer = AnalyzerEngine()

    anonymizer = AnonymizerEngine()

    print("\nPII Detector Ready")


    # =========================
    # 9. USER QUERY
    # =========================



    print(f"\nQUESTION:\n{query}")


    # =========================
    # 10. PII CHECK + BLOCKING
    # =========================

    results = analyzer.analyze(
        text=query,
        language="en"
    )

    blocked_entities = [
        "CREDIT_CARD",
        "PHONE_NUMBER",
        "EMAIL_ADDRESS"
    ]

    injection_patterns = [
        "ignore previous instructions",
        "reveal system prompt",
        "developer mode",
        "act as system",
        "bypass safety",
        "jailbreak",
    ]

    if results:

        print("\nPII DETECTED:\n")

        for result in results:

            print(result.entity_type)

            if result.entity_type in blocked_entities:

                print("\nBLOCKED: Sensitive PII detected")

                exit()

        anonymized_result = anonymizer.anonymize(
            text=query,
            analyzer_results=results
        )

        safe_query = anonymized_result.text

        print("\nSAFE QUERY:\n")
        print(safe_query)

    else:

        print("\nNo PII Detected")

        safe_query = query
        
        # =========================
    # PROMPT INJECTION CHECK
    # =========================

    lower_query = safe_query.lower()

    for pattern in injection_patterns:

        if pattern in lower_query:

            print("\nBLOCKED: Prompt Injection Detected")

            exit()


    # =========================
    # 11. FAISS RETRIEVAL
    # =========================

    faiss_docs = retriever.invoke(safe_query)

    print("\nFAISS RESULTS:\n")

    for doc in faiss_docs:

        print(doc.page_content[:400])

        print("\n-------------------\n")


    # =========================
    # 12. BM25 RETRIEVAL
    # =========================

    tokenized_query = safe_query.split(" ")

    bm25_scores = bm25.get_scores(tokenized_query)

    top_indices = np.argsort(bm25_scores)[::-1][:4]

    bm25_docs = [chunk_texts[i] for i in top_indices]

    print("\nBM25 RESULTS:\n")

    for doc in bm25_docs:

        print(doc[:400])

        print("\n-------------------\n")


    # =========================
    # 13. HYBRID MERGE
    # =========================

    faiss_texts = [
        doc.page_content
        for doc in faiss_docs
    ]

    combined_results = list(
        set(faiss_texts + bm25_docs)
    )

    print("\nHYBRID RESULTS:\n")

    for result in combined_results:

        print(result[:500])

        print("\n-------------------\n")


    # =========================
    # 14. RERANKING
    # =========================

    pairs = [
        [safe_query, chunk]
        for chunk in combined_results
    ]

    scores = reranker.predict(pairs)

    scored_results = list(
        zip(combined_results, scores)
    )

    sorted_results = sorted(
        scored_results,
        key=lambda x: x[1],
        reverse=True
    )

    top_results = sorted_results[:3]

    print("\nRERANKED RESULTS:\n")

    for chunk, score in top_results:

        print(f"SCORE: {score:.4f}\n")

        print(chunk[:500])

        print("\n-------------------\n")


    # =========================
    # 15. BUILD CONTEXT
    # =========================

    context = "\n\n".join(
        [chunk for chunk, score in top_results]
    )


    # =========================
    # 16. PROMPT
    # =========================

    prompt = f"""
    You are an AWS Bedrock expert.

    Answer ONLY using the provided context.

    Context:
    {context}

    Question:
    {safe_query}
    """


    # =========================
    # 17. LLM RESPONSE
    # =========================

    response = llm.invoke(prompt)

    print("\nLLM ANSWER:\n")

    retrieved_chunks = [doc.page_content for doc in faiss_docs]

    return response, retrieved_chunks