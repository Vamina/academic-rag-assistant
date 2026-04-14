import hashlib
import json
import os
import re
import shutil
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


load_dotenv()

MARKDOWN_DIR = Path("data_step01")
CHUNKS_DIR = Path("data_step02")
CHUNK_SIZE = 3500
CHUNK_OVERLAP = 500
MIN_CHARS = 80
MIN_WORDS = 10
GEMINI_MODEL = "gemini-3-flash-preview"
LLM_REVIEW_MAX_CHARS = 6000
LLM_CLEANUP_MAX_LINES = 140

SOURCE_COMMENT_RE = re.compile(r"<!--\s*source_pdf:\s*(.*?)\s*-->")
PAGE_MARKER_RE = re.compile(r"<!--\s*page:\s*(\d+)\s*-->")
NOISE_PATTERNS = [
    "disclaimer",
    "table of contents",
    "thank you",
    "questions?",
    "author:",
    "date:",
    "all rights reserved",
]


def get_source_pdf(markdown_text, markdown_path):
    match = SOURCE_COMMENT_RE.search(markdown_text)
    if match:
        return match.group(1)

    return str(Path("data_step00") / f"{markdown_path.parent.name}.pdf")


def get_course_author(document_name):
    if document_name.startswith("0"):
        return "Lina Faik"

    if document_name.startswith("Cours"):
        return "Alexis Bogroff"

    return "Unknown"


def choose_scope(paths, label):
    print(f"Found {len(paths)} {label}.")
    print(f"First {label[:-1]}: {paths[0]}")
    choice = input("Process [1] first document or [a] all documents? ").strip().lower()

    if choice in {"a", "all", "tous", "tout"}:
        return paths

    return paths[:1]


def clean_markdown_text(markdown_text):
    markdown_text = SOURCE_COMMENT_RE.sub("", markdown_text)
    markdown_text = normalize_bullets_and_noise(markdown_text)
    markdown_text = remove_table_of_contents_blocks(markdown_text)
    markdown_text = remove_repeated_lines(markdown_text)
    markdown_text = remove_consecutive_duplicate_headings(markdown_text)
    markdown_text = merge_fragmented_short_lines(markdown_text)
    markdown_text = normalize_blank_lines(markdown_text)
    return markdown_text.strip()


def normalize_bullets_and_noise(markdown_text):
    cleaned_lines = []

    for line in markdown_text.splitlines():
        stripped = line.strip()
        if PAGE_MARKER_RE.fullmatch(stripped):
            cleaned_lines.append(line.rstrip())
            continue

        if re.fullmatch(r"\d+", stripped):
            continue

        line = re.sub(r"^(\s*)-\s+-\s*", r"\1- ", line)
        line = re.sub(r"[ \t]{2,}", " ", line)
        cleaned_lines.append(line.rstrip())

    return "\n".join(cleaned_lines)


def remove_table_of_contents_blocks(markdown_text):
    lines = markdown_text.splitlines()
    cleaned_lines = []
    index = 0

    while index < len(lines):
        stripped = lines[index].strip()
        normalized = stripped.lower().strip("# ").strip()

        if normalized == "table of contents":
            index += 1
            while index < len(lines):
                next_line = lines[index].strip()
                next_normalized = next_line.lower().strip("# ").strip()

                if PAGE_MARKER_RE.fullmatch(next_line):
                    break
                if next_line.startswith("## ") and next_normalized != "table of contents":
                    break
                if is_likely_toc_line(next_line):
                    index += 1
                    continue
                if not next_line:
                    index += 1
                    continue
                break
            continue

        cleaned_lines.append(lines[index])
        index += 1

    return "\n".join(cleaned_lines)


def is_likely_toc_line(line):
    stripped = line.strip()
    if not stripped:
        return True
    if re.fullmatch(r"\|?[\s:\-\|0-9A-Za-z/&]+", stripped) and len(stripped) <= 90:
        return True
    if re.fullmatch(r"\|?[\s:\-\|]+", stripped):
        return True
    return False


def remove_repeated_lines(markdown_text):
    seen = set()
    cleaned_lines = []

    for line in markdown_text.splitlines():
        normalized = normalize_repeated_line(line)
        if normalized and normalized in seen:
            continue

        if normalized:
            seen.add(normalized)
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def normalize_heading(line):
    return re.sub(r"\s+", " ", line.strip().lower())


def remove_consecutive_duplicate_headings(markdown_text):
    cleaned_lines = []
    last_heading = None

    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            heading = normalize_heading(stripped)
            if heading == last_heading:
                continue
            last_heading = heading
        elif stripped:
            last_heading = None

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def is_mergeable_fragment(line):
    stripped = line.strip()
    if not stripped:
        return False
    if PAGE_MARKER_RE.fullmatch(stripped):
        return False
    if stripped.startswith(("#", "-", "*", "!", "|", ">")):
        return False
    if len(stripped) > 45:
        return False
    if stripped.endswith((".", ":", ";", "?", "!")):
        return False
    return bool(re.search(r"[A-Za-z]", stripped))


def merge_fragmented_short_lines(markdown_text):
    lines = markdown_text.splitlines()
    merged_lines = []
    buffer = []

    def flush_buffer():
        if not buffer:
            return
        if len(buffer) >= 2:
            merged_lines.append(" ".join(part.strip() for part in buffer))
        else:
            merged_lines.append(buffer[0])
        buffer.clear()

    for line in lines:
        if is_mergeable_fragment(line):
            buffer.append(line)
            continue

        flush_buffer()
        merged_lines.append(line)

    flush_buffer()
    return "\n".join(merged_lines)


def normalize_blank_lines(markdown_text):
    markdown_text = re.sub(r"[ \t]+\n", "\n", markdown_text)
    markdown_text = re.sub(r"\n[ \t]+", "\n", markdown_text)
    markdown_text = re.sub(r"\n{3,}", "\n\n", markdown_text)
    return "\n".join(line.rstrip() for line in markdown_text.splitlines())


def normalize_repeated_line(line):
    normalized = re.sub(r"\s+", " ", line).strip().lower()
    if not normalized:
        return None
    if PAGE_MARKER_RE.fullmatch(normalized):
        return None

    is_heading = normalized.startswith("#")
    is_short_line = len(normalized) <= 120
    looks_like_footer = bool(re.search(r"\b(author|date|page|slide)\b", normalized))

    if is_heading or looks_like_footer or is_short_line:
        return normalized

    return None


def load_markdown_documents(markdown_paths):
    documents = []
    for markdown_path in markdown_paths:
        markdown_text = markdown_path.read_text(encoding="utf-8")
        source_pdf = get_source_pdf(markdown_text, markdown_path)
        markdown_text = clean_markdown_text(markdown_text)

        documents.append(
            Document(
                page_content=markdown_text,
                metadata={
                    "auteur du cours": get_course_author(markdown_path.parent.name),
                    "source": source_pdf,
                    "document_dir": str(markdown_path.parent),
                    "title": markdown_path.parent.name,
                },
            )
        )

    return documents


def get_markdown_paths():
    markdown_paths = sorted(MARKDOWN_DIR.glob("*/*.md"))
    if not markdown_paths:
        raise FileNotFoundError(
            f"No Markdown files found in {MARKDOWN_DIR.resolve()}. "
            "Run step01_convert_pdfs_to_markdown.py first."
        )

    return choose_scope(markdown_paths, "Markdown files")


def format_metadata(metadata):
    lines = ["---"]
    for key, value in sorted(metadata.items()):
        safe_value = str(value).replace("\n", " ").strip()
        lines.append(f"{key}: {safe_value}")
    lines.append("---")
    return "\n".join(lines)


def normalize_text(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def rejection_reason(text, seen_hashes):
    normalized = normalize_text(text)
    words = re.findall(r"\w+", normalized)

    if len(normalized) < MIN_CHARS:
        return "too_short"

    if len(words) < MIN_WORDS:
        return "too_few_words"

    alpha_chars = sum(char.isalpha() for char in normalized)
    alpha_ratio = alpha_chars / max(len(normalized), 1)
    if alpha_ratio < 0.45:
        return "low_text_density"

    fingerprint = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    if fingerprint in seen_hashes:
        return "duplicate"
    seen_hashes.add(fingerprint)

    if any(pattern in normalized for pattern in NOISE_PATTERNS) and len(words) < 40:
        return "noise_pattern"

    return None


def build_llm_reviewer():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY is missing. Add it to .env before running step02.")

    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        google_api_key=api_key,
        temperature=0,
    )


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


def cleanup_chunk_with_llm(llm, chunk):
    lines = chunk.page_content.splitlines()
    if len(lines) > LLM_CLEANUP_MAX_LINES:
        return chunk.page_content, "skipped_too_many_lines"

    numbered_lines = "\n".join(f"{index}: {line}" for index, line in enumerate(lines, start=1))
    prompt = f"""
Tu nettoies un chunk Markdown extrait d'un PDF de cours.

Tu ne dois pas reecrire le texte. Tu dois uniquement choisir des lignes a supprimer.

Supprime seulement les lignes qui sont clairement inutiles pour le RAG :
- numero seul
- mot isole non informatif
- fragment OCR incomprehensible
- header/footer repete
- titre de cours repete sans contenu
- ligne de navigation

Ne supprime pas une ligne si elle contient une information de cours.
En cas de doute, ne supprime pas.

Reponds uniquement avec un JSON valide :
{{
  "remove_lines": [1, 4],
  "reason": "raison courte"
}}

Lignes :
{numbered_lines}
""".strip()

    response = get_message_text(llm.invoke(prompt))
    decision = extract_json_object(response)
    remove_lines = set()
    for value in decision.get("remove_lines", []):
        try:
            line_number = int(value)
        except (TypeError, ValueError):
            continue
        if 1 <= line_number <= len(lines):
            remove_lines.add(line_number)

    cleaned_lines = [
        line
        for index, line in enumerate(lines, start=1)
        if index not in remove_lines
    ]
    reason = str(decision.get("reason", "no_reason")).strip() or "no_reason"
    return "\n".join(cleaned_lines).strip(), reason


def extract_json_object(text):
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not match:
        raise ValueError(f"No JSON object found in LLM response: {text}")

    return json.loads(match.group(0))


def review_chunk_with_llm(llm, chunk):
    prompt = f"""
Tu es un filtre de qualite pour un RAG academique base sur des cours.

Tu recois un chunk Markdown extrait automatiquement d'un PDF.
Decide s'il faut le garder pour l'indexation.

Garde le chunk s'il contient une notion de cours, une definition, une explication,
une formule utile, une methode, un exemple, un tableau interpretable, ou un contenu
qui peut aider a repondre a une question d'etudiant.

Rejette le chunk s'il contient surtout :
- disclaimer, auteur, date, copyright
- table des matieres
- titre seul ou slide de transition
- question finale sans contenu
- texte de navigation
- fragment incomprehensible
- contenu trop vague ou non informatif
- bibliographie sans apport direct

En cas de doute, garde le chunk. Il vaut mieux garder un peu de bruit que perdre
une information de cours.

Reponds uniquement avec un JSON valide :
{{
  "keep": true,
  "reason": "raison courte"
}}

Chunk :
\"\"\"
{chunk.page_content[:LLM_REVIEW_MAX_CHARS]}
\"\"\"
""".strip()

    response = get_message_text(llm.invoke(prompt))
    decision = extract_json_object(response)
    keep = bool(decision.get("keep"))
    reason = str(decision.get("reason", "no_reason")).strip() or "no_reason"
    return keep, reason


def append_rejected_chunk(document_dir, chunk, reason):
    rejected_path = document_dir / "_rejected_chunks.md"
    metadata = dict(chunk.metadata)
    metadata["rejection_reason"] = reason

    with rejected_path.open("a", encoding="utf-8") as file:
        file.write(f"{format_metadata(metadata)}\n\n")
        file.write(chunk.page_content.strip())
        file.write("\n\n---\n\n")


def get_chunk_pages(text):
    pages = [int(match.group(1)) for match in PAGE_MARKER_RE.finditer(text)]
    if not pages:
        return None, None

    return min(pages), max(pages)


def strip_page_markers(text):
    return normalize_blank_lines(PAGE_MARKER_RE.sub("", text)).strip()


def write_chunk_files(chunks):
    counters_by_title = {}
    rejected_by_title = {}
    seen_hashes = set()
    llm = build_llm_reviewer()
    llm_attempted_count = 0
    llm_reviewed_count = 0
    llm_error_count = 0
    llm_errors = []

    if CHUNKS_DIR.exists():
        shutil.rmtree(CHUNKS_DIR)
    CHUNKS_DIR.mkdir(parents=True, exist_ok=True)

    for chunk in chunks:
        title = chunk.metadata["title"]
        document_dir = CHUNKS_DIR / title
        document_dir.mkdir(parents=True, exist_ok=True)
        page_start, page_end = get_chunk_pages(chunk.page_content)
        if page_start is not None:
            chunk.metadata["page_start"] = page_start
            chunk.metadata["page_end"] = page_end
        chunk.page_content = strip_page_markers(chunk.page_content)

        reason = rejection_reason(chunk.page_content, seen_hashes)
        if reason:
            rejected_by_title[title] = rejected_by_title.get(title, 0) + 1
            append_rejected_chunk(document_dir, chunk, reason)
            continue

        llm_attempted_count += 1
        try:
            cleaned_text, cleanup_reason = cleanup_chunk_with_llm(llm, chunk)
            if cleaned_text:
                chunk.page_content = normalize_blank_lines(cleaned_text)
            keep, llm_reason = review_chunk_with_llm(llm, chunk)
            llm_reviewed_count += 1
            llm_reason = f"cleanup: {cleanup_reason}; review: {llm_reason}"
        except Exception as error:
            keep = True
            llm_reason = f"llm_error_kept_by_default: {error}"
            llm_error_count += 1
            if len(llm_errors) < 3:
                llm_errors.append(str(error))

        if not keep:
            rejected_by_title[title] = rejected_by_title.get(title, 0) + 1
            append_rejected_chunk(document_dir, chunk, f"llm_rejected: {llm_reason}")
            continue

        counters_by_title[title] = counters_by_title.get(title, 0) + 1
        chunk_index = counters_by_title[title]

        chunk.metadata["chunk_index"] = chunk_index
        chunk.page_content = normalize_blank_lines(chunk.page_content)
        chunk_path = document_dir / f"chunk_{chunk_index:04d}.md"
        chunk_path.write_text(
            f"{format_metadata(chunk.metadata)}\n\n{chunk.page_content.strip()}\n",
            encoding="utf-8",
        )

    accepted_count = sum(counters_by_title.values())
    rejected_count = sum(rejected_by_title.values())
    document_count = len(set(counters_by_title) | set(rejected_by_title))
    return accepted_count, rejected_count, document_count, llm_attempted_count, llm_reviewed_count, llm_error_count, llm_errors


def main():
    markdown_paths = get_markdown_paths()
    documents = load_markdown_documents(markdown_paths)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n# ", "\n\n## ", "\n\n### ", "\n\n", "\n", ". ", " ", ""],
    )
    chunks = text_splitter.split_documents(documents)

    (
        accepted_count,
        rejected_count,
        document_count,
        llm_attempted_count,
        llm_reviewed_count,
        llm_error_count,
        llm_errors,
    ) = write_chunk_files(chunks)

    print(f"Loaded {len(documents)} Markdown sections from {MARKDOWN_DIR}")
    print(f"Wrote {accepted_count} accepted chunks for {document_count} documents in {CHUNKS_DIR.resolve()}")
    print(f"Rejected {rejected_count} chunks. See each document's _rejected_chunks.md file.")
    print(f"Sent {llm_attempted_count} candidate chunks to {GEMINI_MODEL}.")
    print(f"Gemini reviewed {llm_reviewed_count} chunks successfully and errored on {llm_error_count}.")
    for error in llm_errors:
        print(f"Gemini error sample: {error}")


if __name__ == "__main__":
    main()
