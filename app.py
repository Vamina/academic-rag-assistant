import streamlit as st
import os
import re
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# ─────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────

CHROMA_DIR = "./data_step03"
EMBED_MODEL = "all-MiniLM-L6-v2"
GEMINI_MODEL = "gemini-3-flash-preview"

# ─────────────────────────────────────────────
#  INITIALISATION (cached — runs only once)
# ─────────────────────────────────────────────

@st.cache_resource(show_spinner="Chargement de l'assistant…")
def build_components():
    # Embeddings & Vector Store
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vector_db = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    # LLM
    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3,
    )

    # ── RAG chain (LCEL) ─────────────────────────────────────────────────
    rag_prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=(
            "Tu es un assistant pédagogique. Utilise uniquement les extraits "
            "ci-dessous pour répondre à la question. Si tu ne trouves pas la "
            "réponse dans les extraits, dis-le clairement.\n\n"
            "Extraits du corpus :\n{context}\n\n"
            "Question : {question}\n\nRéponse détaillée :"
        ),
    )

    rag_answer_chain = rag_prompt | llm | StrOutputParser()

    # ── Web search — DuckDuckGo (gratuit, sans clé) ──────────────────────
    web_search = DuckDuckGoSearchRun()

    # ── Router ───────────────────────────────────────────────────────────
    router_prompt = PromptTemplate(
        input_variables=["question"],
        template=(
            "Tu es un routeur pour un assistant académique. "
            "Réponds par UN SEUL mot : rag | web | chat\n\n"
            "- rag   : question sur contenu de cours / documents internes\n"
            "- web   : question nécessitant des infos récentes ou externes\n"
            "- chat  : salutation ou conversation générale\n\n"
            "Question : {question}\nDécision :"
        ),
    )
    router_chain = router_prompt | llm | StrOutputParser()

    return llm, retriever, rag_answer_chain, web_search, router_chain


llm, retriever, rag_answer_chain, web_search, router_chain = build_components()


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def build_history_text(messages: list, n_last: int = 6) -> str:
    """Return the last n exchanges as plain text for prompt injection."""
    recent = messages[-(n_last * 2):]
    lines = []
    for m in recent:
        role = "Utilisateur" if m["role"] == "user" else "Assistant"
        lines.append(f"{role}: {m['content']}")
    return "\n".join(lines)


def get_message_text(message):
    content = message.content
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))
            else:
                parts.append(str(item))
        return "\n".join(part for part in parts if part)

    return str(content)


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def format_source(doc):
    source = doc.metadata.get("source", "?")
    return {
        "name": os.path.basename(source),
    }


def render_sources(sources):
    names = []
    for src in sources:
        name = src.get("name")
        if name and name not in names:
            names.append(name)

    for name in names:
        st.write(f"- {name}")


# ─────────────────────────────────────────────
#  ROUTING & ANSWERING
# ─────────────────────────────────────────────

def route_and_answer(question: str, history: str):
    """
    Returns (answer: str, route: str, sources: list | None)
      route   → "rag" | "web" | "chat"
      sources → list of {"name": str, "page": str|int|None}  or None
    """
    raw_route = router_chain.invoke({"question": question}).strip().lower()
    route = "rag" if "rag" in raw_route else ("web" if "web" in raw_route else "chat")

    # ── RAG ──────────────────────────────────────────────────────────────
    if route == "rag":
        docs = retriever.invoke(question)
        answer = rag_answer_chain.invoke(
            {
                "context": format_docs(docs),
                "question": question,
            }
        )
        sources = [format_source(doc) for doc in docs]
        return answer, "rag", sources

    # ── WEB ──────────────────────────────────────────────────────────────
    if route == "web":
        search_text = web_search.invoke(question)
        prompt = (
            f"Résultats de recherche web :\n\n{search_text}\n\n"
            f"Conversation précédente :\n{history}\n\n"
            f"Question : {question}\n\n"
            "Réponds en français en t'appuyant sur les résultats ci-dessus."
        )
        answer = get_message_text(llm.invoke(prompt))
        sources = [{"name": "DuckDuckGo Search"}]
        return answer, "web", sources

    # ── CHAT ─────────────────────────────────────────────────────────────
    prompt = (
        "Tu es un assistant académique sympathique.\n"
        f"Conversation précédente :\n{history}\n\n"
        f"Utilisateur : {question}\nAssistant :"
    )
    answer = get_message_text(llm.invoke(prompt))
    return answer, "chat", None


# ─────────────────────────────────────────────
#  UI
# ─────────────────────────────────────────────

st.set_page_config(page_title="Assistant Académique", page_icon="🎓", layout="centered")
st.title("🎓 Assistant Académique")
st.caption("Pose une question de cours, demande une recherche web, ou discute librement.")

if "messages" not in st.session_state:
    st.session_state.messages = []

ICONS = {"rag": "📚 Corpus", "web": "🌐 Web", "chat": "💬 Chat"}

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Paramètres")
    show_route = st.toggle("Afficher la source de réponse", value=True)
    if st.button("🗑️ Effacer la conversation"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown(
        "**Sources possibles :**\n"
        "- 📚 **Corpus** – documents du cours\n"
        "- 🌐 **Web** – DuckDuckGo\n"
        "- 💬 **Chat** – conversation libre"
    )
    st.markdown("---")
    st.markdown(f"🤖 Modèle : `{GEMINI_MODEL}`")

# ── Chat history display ──────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("📎 Sources"):
                render_sources(msg["sources"])
        if show_route and msg.get("route"):
            st.caption(f"Source : {ICONS.get(msg['route'], msg['route'])}")

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Pose ta question ici…"):
    prompt = prompt.strip()
    if not prompt:
        st.stop()

    # Afficher message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Construire l'historique
    history_text = build_history_text(st.session_state.messages[:-1])

    # Générer la réponse
    with st.chat_message("assistant"):
        with st.spinner("Recherche en cours…"):
            answer, route, sources = route_and_answer(prompt, history_text)

        st.markdown(answer)

        if sources:
            with st.expander("📎 Sources"):
                render_sources(sources)

        if show_route:
            st.caption(f"Source : {ICONS.get(route, route)}")

    # Stocker la réponse
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "route": route,
        "sources": sources,
    })
