import os
import streamlit as st
from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains import RetrievalQA

load_dotenv()


# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="Academic Assistant",
    page_icon="🎓",
    layout="wide"
)


# -----------------------------
# Custom CSS
# -----------------------------
st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }

        .subtitle {
            color: #9ca3af;
            margin-bottom: 1.2rem;
        }

        .small-muted {
            color: #9ca3af;
            font-size: 0.9rem;
            opacity: 0.85;
        }

        .example-title {
            font-size: 1rem;
            font-weight: 600;
            margin-bottom: 0.6rem;
        }

        section[data-testid="stSidebar"] {
            background-color: #111827;
        }

        div[data-testid="stMetric"] {
            background-color: rgba(255,255,255,0.03);
            padding: 0.8rem;
            border-radius: 12px;
        }

        .welcome-box {
            padding: 1rem 1.2rem;
            border-radius: 14px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# RAG initialization
# -----------------------------
@st.cache_resource
def initialize_rag(k_value: int, temperature_value: float):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    vector_db = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=temperature_value
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_db.as_retriever(search_kwargs={"k": k_value}),
        return_source_documents=True
    )

    return qa_chain


@st.cache_resource
def get_vector_db():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_db = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
    return vector_db


def get_chunk_count():
    try:
        vector_db = get_vector_db()
        data = vector_db.get()
        return len(data["ids"])
    except Exception:
        return "N/A"


# -----------------------------
# Helpers
# -----------------------------
def build_chain():
    st.session_state.qa_chain = initialize_rag(
        st.session_state.k_value,
        st.session_state.temperature_value
    )


def format_sources_for_history(sources):
    formatted_sources = []
    for doc in sources:
        formatted_sources.append(
            {
                "source": os.path.basename(doc.metadata.get("source", "unknown source")),
                "page": doc.metadata.get("page", "N/A"),
            }
        )
    return formatted_sources


def ask_question(user_prompt: str):
    st.session_state.messages.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching your course material..."):
            try:
                response = st.session_state.qa_chain.invoke({"query": user_prompt})
                answer = response["result"]
                sources = response.get("source_documents", [])

                st.markdown(answer)

                if sources:
                    with st.expander("📚 Sources", expanded=False):
                        seen = set()
                        for doc in sources:
                            source_name = os.path.basename(doc.metadata.get("source", "unknown source"))
                            page = doc.metadata.get("page", "N/A")
                            key = (source_name, page)

                            if key not in seen:
                                seen.add(key)
                                st.markdown(
                                    f"<span class='small-muted'>• {source_name} — page {page}</span>",
                                    unsafe_allow_html=True
                                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": format_sources_for_history(sources)
                    }
                )

            except Exception as e:
                st.error(f"Error while generating the answer: {e}")


# -----------------------------
# Session state
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "k_value" not in st.session_state:
    st.session_state.k_value = 3

if "temperature_value" not in st.session_state:
    st.session_state.temperature_value = 0.3

if "qa_chain" not in st.session_state:
    build_chain()


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    new_k = st.slider(
        "Retrieved chunks (k)",
        min_value=1,
        max_value=8,
        value=st.session_state.k_value,
        help="Maior valor traz mais contexto, mas também pode trazer mais ruído."
    )

    new_temp = st.slider(
        "Model temperature",
        min_value=0.0,
        max_value=1.0,
        value=st.session_state.temperature_value,
        step=0.1,
        help="Menor = mais factual. Maior = mais criativo."
    )

    if new_k != st.session_state.k_value or new_temp != st.session_state.temperature_value:
        st.session_state.k_value = new_k
        st.session_state.temperature_value = new_temp
        build_chain()
        st.success("Settings updated.")

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.markdown("<div class='example-title'>💡 Example questions</div>", unsafe_allow_html=True)

    example_questions = [
        "What is deep learning?",
        "What is NLP?",
        "Explain stationarity in time series.",
        "What is the difference between interpretability and explainability?",
        "What are the advantages of random forests?"
    ]

    for q in example_questions:
        if st.button(q, use_container_width=True):
            st.session_state.pending_question = q
            st.rerun()

    st.divider()
    st.caption("Built with Streamlit + Chroma + LangChain + Gemini")


# -----------------------------
# Header
# -----------------------------
st.markdown('<div class="main-title">🎓 Academic Assistant</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Ask questions about your course documents and get grounded answers with sources.</div>',
    unsafe_allow_html=True
)

chunk_count = get_chunk_count()

col1, col2, col3 = st.columns(3)
col1.metric("Indexed chunks", str(chunk_count))
col2.metric("Retriever k", str(st.session_state.k_value))
col3.metric("Temperature", str(st.session_state.temperature_value))


# -----------------------------
# Empty state
# -----------------------------
if not st.session_state.messages:
    st.markdown(
        """
        <div class="welcome-box">
            <strong>Welcome 👋</strong><br><br>
            Ask a question about your PDFs, lecture slides, or class materials.<br><br>
            You can try:
            <ul>
                <li><strong>What is deep learning?</strong></li>
                <li><strong>Summarize the NLP lecture</strong></li>
                <li><strong>Explain DBSCAN simply</strong></li>
                <li><strong>What is cross-validation?</strong></li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )


# -----------------------------
# Chat history
# -----------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("📚 Sources", expanded=False):
                seen = set()
                for source in message["sources"]:
                    key = (source["source"], source["page"])
                    if key not in seen:
                        seen.add(key)
                        st.markdown(
                            f"<span class='small-muted'>• {source['source']} — page {source['page']}</span>",
                            unsafe_allow_html=True
                        )


# -----------------------------
# Chat input
# -----------------------------
prompt = st.chat_input("Ask a question about your classes...")

if "pending_question" in st.session_state:
    prompt = st.session_state.pending_question
    del st.session_state.pending_question

if prompt and prompt.strip():
    ask_question(prompt)