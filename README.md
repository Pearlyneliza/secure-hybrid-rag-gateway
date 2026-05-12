# Secure Hybrid RAG Gateway

A secure enterprise-style Retrieval-Augmented Generation (RAG) system designed for document intelligence and protected AI interactions.  
The application combines semantic retrieval, keyword retrieval, reranking, and guardrail-based security mechanisms to deliver grounded responses from large-scale AWS Bedrock documentation.

---

## Overview

This project implements a production-oriented RAG pipeline with integrated AI security controls.  
The system retrieves relevant context from enterprise documentation using hybrid retrieval techniques and generates grounded responses using a locally hosted Llama3 model.

The architecture also includes prompt injection defense and Personally Identifiable Information (PII) detection to simulate real-world enterprise AI gateway behavior.

---

## Core Features

### Retrieval Pipeline
- FAISS vector similarity search
- BM25 keyword retrieval
- Hybrid retrieval merging
- CrossEncoder reranking for relevance optimization

### Security and Guardrails
- Prompt injection detection
- PII detection using Microsoft Presidio
- Sensitive query blocking
- Query sanitization layer

### AI Stack
- Local Llama3 inference via Ollama
- LangChain orchestration
- Streamlit conversational interface
- FastAPI backend support

---

## System Architecture

User Query  
→ PII Detection  
→ Prompt Injection Defense  
→ FAISS Semantic Retrieval  
→ BM25 Keyword Retrieval  
→ Hybrid Context Merge  
→ CrossEncoder Reranking  
→ LLM Generation  
→ Streamlit UI Response

---

## Technology Stack

| Component | Technology |
|---|---|
| Framework | LangChain |
| UI | Streamlit |
| Backend API | FastAPI |
| Vector Database | FAISS |
| Keyword Retrieval | BM25 |
| Embeddings | SentenceTransformers |
| Reranker | CrossEncoder |
| LLM | Llama3 via Ollama |
| Guardrails | Microsoft Presidio |

---

## Project Structure

```text
secure_rag_gateway/
│
├── app.py
├── main.py
├── api.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
└── docs/
```

---

## Installation

```bash
git clone <repository_url>

cd secure_rag_gateway

pip install -r requirements.txt
```

---

## Running the Streamlit Application

```bash
streamlit run app.py
```

---

## Running the FastAPI Backend

```bash
uvicorn api:app --reload
```

---

## Security Capabilities

The system currently supports:

- Credit card detection
- Email detection
- Phone number detection
- Prompt injection pattern blocking
- Sensitive query interception

---

## Future Improvements

- Self-healing retrieval
- Role-based document access
- Persistent vector database
- Docker containerization
- Authentication layer
- LangSmith tracing and observability
- Cloud deployment pipeline

---

## Author

Pearlyn Elizabeth

## Application Preview

### Main Chat Interface

![Main UI](assets/main_up.jpg)

---

### Security Guardrails

![Security](assets/guardrails.jpg)

---

### Working Demo

Upload the MP4 demo to LinkedIn or GitHub separately.

File:
`assets/workings.mp4`