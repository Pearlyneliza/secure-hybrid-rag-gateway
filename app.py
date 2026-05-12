import streamlit as st

from main import ask_ai


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Secure RAG Gateway",
    page_icon="🔐",
    layout="wide"
)


# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #161A23;
}

.stChatMessage {
    border-radius: 18px;
    padding: 12px;
}

h1, h2, h3 {
    color: white;
}

.small-text {
    color: #9CA3AF;
    font-size: 14px;
}

.feature-card {
    padding: 10px;
    border-radius: 12px;
    background-color: #1E2530;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)


# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.markdown("# 🔐 Secure RAG Gateway")

    st.markdown("### Enterprise AI Security Pipeline")

    st.markdown("---")

    st.markdown("## 🚀 Features")

    features = [
        "Hybrid Retrieval",
        "FAISS Vector Search",
        "BM25 Search",
        "CrossEncoder Reranking",
        "PII Detection",
        "Prompt Injection Defense",
        "Local LLM (Llama3)",
        "AWS Bedrock Knowledge Base"
    ]

    for feature in features:

        st.markdown(
            f"""
            <div class="feature-card">
            ✅ {feature}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.success("AI Security Layer Active")


# =========================
# HERO SECTION
# =========================

st.markdown("""
# 🔐 Secure Hybrid RAG Gateway

### Enterprise-grade AI Retrieval System with Security Guardrails

Built with:
- LangChain
- Streamlit
- FAISS
- BM25
- Ollama
- Presidio
""")

st.markdown("---")


# =========================
# SESSION STATE
# =========================

if "messages" not in st.session_state:

    st.session_state.messages = []


# =========================
# DISPLAY CHAT HISTORY
# =========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =========================
# CHAT INPUT
# =========================

query = st.chat_input(
    "Ask anything about AWS Bedrock..."
)


# =========================
# PROCESS QUERY
# =========================

if query:

    # USER MESSAGE
    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):

        st.markdown(query)


    # ASSISTANT RESPONSE
    with st.chat_message("assistant"):

        with st.spinner("🔍 Running secure retrieval pipeline..."):

            response, retrieved_chunks = ask_ai(query)

        st.markdown(response)


        # =========================
        # RETRIEVED CONTEXT
        # =========================

        with st.expander("📚 View Retrieved Context"):

            for i, chunk in enumerate(retrieved_chunks):

                st.markdown(f"### Chunk {i+1}")

                st.write(chunk)

                st.markdown("---")


    # SAVE ASSISTANT MESSAGE
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )


# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown("""
<div class="small-text">
Built using LangChain, Streamlit, FAISS, BM25, Ollama, SentenceTransformers, and Presidio
</div>
""", unsafe_allow_html=True)