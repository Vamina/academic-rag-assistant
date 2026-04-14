import streamlit as st
import os
import json
import random
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import requests
from bs4 import BeautifulSoup
from langchain.tools import tool

load_dotenv()

# ─────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────

CHROMA_DIR = "./data_step03"
EMBED_MODEL = "all-MiniLM-L6-v2"
GEMINI_MODEL = "gemini-2.5-flash"

# ─────────────────────────────────────────────
#  INITIALISATION
# ─────────────────────────────────────────────

@st.cache_resource(show_spinner="Chargement de l'assistant…")
def build_components():
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vector_db = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
    retriever = vector_db.as_retriever(search_kwargs={"k": 6})

    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3,
    )

    # RAG chain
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

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_answer_chain = (
        RunnablePassthrough.assign(
            context=lambda x: format_docs(retriever.invoke(x["question"]))
        )
        | rag_prompt
        | llm
        | StrOutputParser()
    )

    web_search = DuckDuckGoSearchRun()

    router_prompt = PromptTemplate(
        input_variables=["question"],
        template=(
            "Tu es le cerveau d'un assistant académique. Décide de la meilleure source.\n\n"
            "Réponds par UN SEUL mot : \n"
            "- calendar : question sur une DATE, un RENDU, ou un COURS spécifique (ex: 'quand est le prochain cours ?')\n"
            "- rag   : question sur contenu de cours / documents internes\n"
            "- web   : question sur un sujet externe ou inconnu\n"
            "- chat  : salutation ou conversation générale\n\n"
            "Question : {question}\nDécision :"
        ),
    )
    router_chain = router_prompt | llm | StrOutputParser()

    return llm, retriever, rag_answer_chain, web_search, router_chain


llm, retriever, rag_answer_chain, web_search, router_chain = build_components()


#-----------------------------------------------------
#TOOL -  CALENDAR
#---------------------------------

@tool

def consult_school_calendar(query: str):
    """
    Consulte le calendrier académique DUSDA. 
    Version optimisée pour inclure toute l'année (Mars, Avril, Mai).
    """
    url = "https://dafniskra.github.io/DUSDA/cal2.html"
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 1. REMOVE LINKS: We don't need the URLs, just the words.
        # This saves thousands of characters!
        for a in soup.find_all('a'):
            a.unwrap() # Keeps the text inside the link but removes the URL

        # 2. Clean up noise
        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()
            
        # 3. Get text with clear separators
        text = soup.get_text(separator=' | ', strip=True)
        
        # 4. INCREASE LIMIT: Gemini 1.5 Flash has a huge brain. 
        # We can safely send 30,000 characters now.
        return text[:30000] 
    except Exception as e:
        return f"Erreur lors de la lecture du calendrier : {e}"

# ─────────────────────────────────────────────
#  HELPERS — CHAT
# ─────────────────────────────────────────────

def build_history_text(messages: list, n_last: int = 6) -> str:
    recent = messages[-(n_last * 2):]
    lines = []
    for m in recent:
        role = "Utilisateur" if m["role"] == "user" else "Assistant"
        lines.append(f"{role}: {m['content']}")
    return "\n".join(lines)


def route_and_answer(question: str, history: str):
    # 1. Decide the route
    raw_route = router_chain.invoke({"question": question}).strip().lower()
    
    # 2. Handle Calendar (Live Scraper)
    if "calendar" in raw_route:
        with st.spinner("📅 Consultation du calendrier..."):
            calendar_data = consult_school_calendar.invoke(question)
            prompt = (
                f"Données du calendrier : {calendar_data}\n\n"
                f"Question : {question}\n"
                "Réponds avec précision (Date, Heure, Matière). Si absent, dis-le."
            )
            # Use .content directly to avoid needing the helper function
            answer = llm.invoke(prompt).content
            return answer, "calendar", [{"name": "Calendrier GitHub", "page": None}]

    # 3. Handle RAG with Web Fallback
    if "rag" in raw_route or "web" in raw_route:
        docs = retriever.invoke(question)
        
        # FALLBACK: If no documents are found, force 'web' route
        if not docs or "web" in raw_route:
            with st.spinner("🌐 Recherche sur le web..."):
                search_text = web_search.invoke(question)
                prompt = (
                    f"Résultats web :\n{search_text}\n\n"
                    f"Historique :\n{history}\n\n"
                    f"Question : {question}\n"
                    "Réponds en français de manière pédagogique."
                )
                answer = llm.invoke(prompt).content
                return answer, "web", [{"name": "DuckDuckGo Search", "page": None}]
        
        # Normal RAG if docs were found
        answer = rag_answer_chain.invoke({"question": question})
        sources = [
            {
                "name": os.path.basename(doc.metadata.get("source", "?")),
                "page": doc.metadata.get("page", "?"),
            }
            for doc in docs
        ]
        return answer, "rag", sources

    # 4. Handle Chat (Salutations)
    prompt = f"Tu es un assistant académique. Historique:\n{history}\nUtilisateur: {question}"
    answer = llm.invoke(prompt).content
    return answer, "chat", None


# ─────────────────────────────────────────────
#  HELPERS — QUIZZ
# ─────────────────────────────────────────────

def generate_quiz(topic: str, source: str, n_questions: int = 5) -> list[dict]:
    """
    Génère n questions mixtes (QCM, Vrai/Faux, ouverte) au format JSON.
    Retourne une liste de dicts.
    """
    # Récupérer le contexte selon la source choisie
    if source == "corpus":
        docs = retriever.invoke(topic)
        context = "\n\n".join(doc.page_content for doc in docs)
        context_instruction = f"Appuie-toi UNIQUEMENT sur ce contexte :\n{context}"
    elif source == "web":
        context = web_search.invoke(topic)
        context_instruction = f"Appuie-toi sur ces résultats web :\n{context}"
    else:  # libre
        context_instruction = f"Génère des questions sur le sujet : {topic}"

    prompt = f"""
Tu es un générateur de quizz pédagogique.
{context_instruction}

Génère exactement {n_questions} questions variées sur le sujet "{topic}".
Mix obligatoire : au moins 1 QCM, 1 Vrai/Faux, 1 question ouverte.

Réponds UNIQUEMENT avec un tableau JSON valide, sans texte avant ni après, sans balises markdown.
Format strict :
[
  {{
    "type": "qcm",
    "question": "...",
    "choices": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A",
    "explanation": "..."
  }},
  {{
    "type": "vrai_faux",
    "question": "...",
    "answer": "Vrai",
    "explanation": "..."
  }},
  {{
    "type": "ouverte",
    "question": "...",
    "answer": "Réponse attendue complète...",
    "explanation": "..."
  }}
]
"""
    raw = llm.invoke(prompt).content.strip()
    # Nettoyer d'éventuels backticks markdown
    raw = raw.replace("```json", "").replace("```", "").strip()
    questions = json.loads(raw)
    random.shuffle(questions)
    return questions


def check_open_answer(question: str, expected: str, user_answer: str) -> tuple[str, str]:
    """Utilise le LLM pour corriger une réponse ouverte. Retourne (verdict, feedback)."""
    prompt = (
        f"Question : {question}\n"
        f"Réponse attendue : {expected}\n"
        f"Réponse de l'étudiant : {user_answer}\n\n"
        "Évalue la réponse de l'étudiant. Réponds en JSON strict :\n"
        '{"verdict": "correct" ou "partiel" ou "incorrect", "feedback": "explication courte"}'
    )
    raw = llm.invoke(prompt).content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    data = json.loads(raw)
    return data["verdict"], data["feedback"]


# ─────────────────────────────────────────────
#  UI — PAGE CONFIG
# ─────────────────────────────────────────────

st.set_page_config(page_title="Assistant Académique", page_icon="🎓", layout="centered")
st.title("🎓 Assistant Académique")
st.caption("Pose une question de cours, demande une recherche web, ou discute librement.")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "quiz_active" not in st.session_state:
    st.session_state.quiz_active = False
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []
if "quiz_index" not in st.session_state:
    st.session_state.quiz_index = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}      # {index: {"user": ..., "verdict": ...}}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False  # réponse courante soumise ?

ICONS = {"rag": "📚 Corpus", "web": "🌐 Web", "chat": "💬 Chat"}

# ─────────────────────────────────────────────
#  UI — SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.header("⚙️ Paramètres")
    show_route = st.toggle("Afficher la source de réponse", value=True)
    if st.button("🗑️ Effacer la conversation"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    # ── Bouton Quizz ──
    st.subheader("📝 Générateur de Quizz")

    quiz_topic = st.text_input("Sujet du quizz", placeholder="ex: les réseaux de neurones")
    quiz_source = st.selectbox(
        "Source",
        options=["corpus", "web", "libre"],
        format_func=lambda x: {"corpus": "📚 Corpus (cours)", "web": "🌐 Web", "libre": "✍️ Sujet libre"}[x],
    )
    quiz_n = st.slider("Nombre de questions", min_value=3, max_value=10, value=5)

    if st.button("🚀 Générer le quizz", use_container_width=True):
        if not quiz_topic.strip():
            st.warning("Saisis un sujet d'abord.")
        else:
            with st.spinner("Génération du quizz…"):
                try:
                    questions = generate_quiz(quiz_topic.strip(), quiz_source, quiz_n)
                    st.session_state.quiz_questions = questions
                    st.session_state.quiz_index = 0
                    st.session_state.quiz_score = 0
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_active = True
                    st.rerun()
                except Exception as e:
                    st.error(f"Erreur lors de la génération : {e}")

    if st.session_state.quiz_active:
        st.markdown("---")
        if st.button("❌ Quitter le quizz", use_container_width=True):
            st.session_state.quiz_active = False
            st.rerun()

    st.markdown("---")
    st.markdown(
        "**Sources chat :**\n"
        "- 📚 **Corpus** – documents du cours\n"
        "- 🌐 **Web** – DuckDuckGo\n"
        "- 💬 **Chat** – conversation libre"
    )
    st.markdown(f"🤖 Modèle : `{GEMINI_MODEL}`")


# ─────────────────────────────────────────────
#  UI — QUIZZ (prioritaire sur le chat)
# ─────────────────────────────────────────────

if st.session_state.quiz_active:
    questions = st.session_state.quiz_questions
    idx = st.session_state.quiz_index
    total = len(questions)

    st.markdown("---")
    st.subheader(f"📝 Quizz — Question {idx + 1} / {total}")
    progress = (idx) / total
    st.progress(progress)

    # ── Quizz terminé ──
    if idx >= total:
        score = st.session_state.quiz_score
        st.success(f"## ✅ Quizz terminé ! Score : {score} / {total}")

        # Récapitulatif
        st.markdown("### Récapitulatif")
        for i, q in enumerate(questions):
            rec = st.session_state.quiz_answers.get(i, {})
            verdict = rec.get("verdict", "?")
            icon = "✅" if verdict == "correct" else ("⚠️" if verdict == "partiel" else "❌")
            with st.expander(f"{icon} Q{i+1} — {q['question'][:60]}…"):
                st.write(f"**Ta réponse :** {rec.get('user', '—')}")
                st.write(f"**Bonne réponse :** {q['answer']}")
                st.info(f"💡 {q['explanation']}")
                if rec.get("feedback"):
                    st.write(f"**Feedback :** {rec['feedback']}")

        if st.button("🔄 Nouveau quizz"):
            st.session_state.quiz_active = False
            st.rerun()

    else:
        # ── Question en cours ──
        q = questions[idx]
        q_type = q["type"]
        already_answered = idx in st.session_state.quiz_answers

        st.markdown(f"**{q['question']}**")
        st.caption(f"Type : {'QCM' if q_type == 'qcm' else 'Vrai / Faux' if q_type == 'vrai_faux' else 'Question ouverte'}")

        # ── QCM ──
        if q_type == "qcm":
            choice = st.radio(
                "Choisis une réponse :",
                options=q["choices"],
                key=f"qcm_{idx}",
                disabled=already_answered,
            )
            if not already_answered:
                if st.button("Valider", key=f"val_{idx}"):
                    selected_letter = choice[0]  # "A", "B", etc.
                    correct = selected_letter == q["answer"]
                    verdict = "correct" if correct else "incorrect"
                    if correct:
                        st.session_state.quiz_score += 1
                    st.session_state.quiz_answers[idx] = {"user": choice, "verdict": verdict, "feedback": ""}
                    st.session_state.quiz_submitted = True
                    st.rerun()
            else:
                rec = st.session_state.quiz_answers[idx]
                if rec["verdict"] == "correct":
                    st.success(f"✅ Bonne réponse !")
                else:
                    st.error(f"❌ Mauvaise réponse. La bonne réponse était : **{q['answer']}**")
                st.info(f"💡 {q['explanation']}")

        # ── Vrai / Faux ──
        elif q_type == "vrai_faux":
            choice = st.radio(
                "Vrai ou Faux ?",
                options=["Vrai", "Faux"],
                key=f"vf_{idx}",
                disabled=already_answered,
            )
            if not already_answered:
                if st.button("Valider", key=f"val_{idx}"):
                    correct = choice == q["answer"]
                    verdict = "correct" if correct else "incorrect"
                    if correct:
                        st.session_state.quiz_score += 1
                    st.session_state.quiz_answers[idx] = {"user": choice, "verdict": verdict, "feedback": ""}
                    st.rerun()
            else:
                rec = st.session_state.quiz_answers[idx]
                if rec["verdict"] == "correct":
                    st.success("✅ Bonne réponse !")
                else:
                    st.error(f"❌ Mauvaise réponse. La bonne réponse était : **{q['answer']}**")
                st.info(f"💡 {q['explanation']}")

        # ── Ouverte ──
        elif q_type == "ouverte":
            user_answer = st.text_area(
                "Ta réponse :",
                key=f"open_{idx}",
                disabled=already_answered,
            )
            if not already_answered:
                if st.button("Valider", key=f"val_{idx}"):
                    if user_answer.strip():
                        with st.spinner("Correction en cours…"):
                            verdict, feedback = check_open_answer(
                                q["question"], q["answer"], user_answer
                            )
                        if verdict == "correct":
                            st.session_state.quiz_score += 1
                        elif verdict == "partiel":
                            st.session_state.quiz_score += 0.5
                        st.session_state.quiz_answers[idx] = {
                            "user": user_answer,
                            "verdict": verdict,
                            "feedback": feedback,
                        }
                        st.rerun()
                    else:
                        st.warning("Écris une réponse avant de valider.")
            else:
                rec = st.session_state.quiz_answers[idx]
                verdict_icons = {"correct": "✅", "partiel": "⚠️", "incorrect": "❌"}
                verdict_labels = {"correct": "Correct !", "partiel": "Partiellement correct", "incorrect": "Incorrect"}
                v = rec["verdict"]
                st.markdown(f"{verdict_icons.get(v,'?')} **{verdict_labels.get(v,'?')}**")
                st.info(f"💡 Réponse attendue : {q['answer']}")
                if rec.get("feedback"):
                    st.write(f"**Feedback :** {rec['feedback']}")

        # Bouton suivant (visible uniquement après validation)
        if idx in st.session_state.quiz_answers:
            st.markdown("---")
            if st.button("Question suivante ➡️", key=f"next_{idx}"):
                st.session_state.quiz_index += 1
                st.session_state.quiz_submitted = False
                st.rerun()

    st.markdown("---")
    st.stop()   # Ne pas afficher le chat pendant le quizz


# ─────────────────────────────────────────────
#  UI — CHAT
# ─────────────────────────────────────────────

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("📎 Sources"):
                for src in msg["sources"]:
                    if src["page"] is not None:
                        st.write(f"• **{src['name']}** — page {src['page']}")
                    else:
                        st.write(f"• {src['name']}")
        if show_route and msg.get("route"):
            st.caption(f"Source : {ICONS.get(msg['route'], msg['route'])}")

if prompt := st.chat_input("Pose ta question ici…"):
    prompt = prompt.strip()
    if not prompt:
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    history_text = build_history_text(st.session_state.messages[:-1])

    with st.chat_message("assistant"):
        with st.spinner("Recherche en cours…"):
            answer, route, sources = route_and_answer(prompt, history_text)

        st.markdown(answer)

        if sources:
            with st.expander("📎 Sources"):
                for src in sources:
                    if src["page"] is not None:
                        st.write(f"• **{src['name']}** — page {src['page']}")
                    else:
                        st.write(f"• {src['name']}")

        if show_route:
            st.caption(f"Source : {ICONS.get(route, route)}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "route": route,
        "sources": sources,
    })
