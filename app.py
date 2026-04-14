import streamlit as st
import json
import os
import re
from pathlib import Path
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
MAX_IMAGES_PER_SOURCE = 2
MAX_TOTAL_SOURCE_IMAGES = 4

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


def replace_image_links_for_llm(text):
    return re.sub(
        r"!\[[^\]]*\]\(([^)]+)\)",
        r"[Image associee disponible dans les sources: \1]",
        text,
    )


def format_docs(docs):
    return "\n\n".join(replace_image_links_for_llm(doc.page_content) for doc in docs)


def extract_image_paths(doc):
    manifest_images = extract_page_images(doc)
    if manifest_images:
        return manifest_images

    document_dir = doc.metadata.get("document_dir")
    if not document_dir:
        return []

    image_paths = []
    for match in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", doc.page_content):
        image_ref = match.group(1).strip()
        image_path = Path(image_ref)
        if not image_path.is_absolute():
            image_path = Path(document_dir) / image_path
        if image_path.exists():
            image_paths.append(str(image_path))

    return image_paths


def extract_page_images(doc):
    manifest_path = doc.metadata.get("images_manifest")
    page_start = doc.metadata.get("page_start")
    page_end = doc.metadata.get("page_end")
    document_dir = doc.metadata.get("document_dir")

    if not manifest_path or page_start is None or page_end is None or not document_dir:
        return []

    try:
        page_start = int(page_start)
        page_end = int(page_end)
    except (TypeError, ValueError):
        return []

    manifest_file = Path(manifest_path)
    if not manifest_file.exists():
        return []

    try:
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []

    image_paths = []
    for image_ref, info in manifest.items():
        try:
            page = int(info.get("page"))
        except (AttributeError, TypeError, ValueError):
            continue

        if page_start <= page <= page_end:
            image_path = Path(document_dir) / image_ref
            if image_path.exists():
                image_paths.append(str(image_path))

    return image_paths


def format_source(doc):
    source = doc.metadata.get("source", "?")
    page_start = doc.metadata.get("page_start")
    page_end = doc.metadata.get("page_end")
    return {
        "name": os.path.basename(source),
        "chunk_file": doc.metadata.get("chunk_file"),
        "chunk_index": doc.metadata.get("chunk_index"),
        "page_start": page_start,
        "page_end": page_end,
        "content": doc.page_content,
        "images": extract_image_paths(doc),
    }


def render_sources(sources):
    rendered_image_count = 0

    for index, src in enumerate(sources, start=1):
        label = src["name"]
        if src.get("chunk_index"):
            label = f"{label} · chunk {src['chunk_index']}"
        if src.get("page_start"):
            if src.get("page_end") and src["page_end"] != src["page_start"]:
                label = f"{label} · pages {src['page_start']}-{src['page_end']}"
            else:
                label = f"{label} · page {src['page_start']}"

        st.markdown(f"**{index}. {label}**")

        if src.get("chunk_file"):
            st.caption(src["chunk_file"])

        with st.expander("Voir le chunk"):
            st.markdown(src.get("content", ""))

        source_images = src.get("images", [])[:MAX_IMAGES_PER_SOURCE]
        remaining_slots = MAX_TOTAL_SOURCE_IMAGES - rendered_image_count
        if remaining_slots <= 0:
            continue

        for image_path in source_images[:remaining_slots]:
            st.image(image_path, caption=Path(image_path).name)
            rendered_image_count += 1

        hidden_count = len(src.get("images", [])) - len(source_images)
        if hidden_count > 0:
            st.caption(f"{hidden_count} image(s) supplementaire(s) masquee(s) pour cette source.")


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
        sources = [{"name": "DuckDuckGo Search", "images": [], "content": search_text}]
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
