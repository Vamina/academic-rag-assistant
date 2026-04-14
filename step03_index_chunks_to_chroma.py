import shutil
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings


CHUNKS_DIR = Path("data_step02")
CHROMA_DIR = Path("data_step03")
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def parse_chunk_file(chunk_path):
    text = chunk_path.read_text(encoding="utf-8")
    metadata = {
        "chunk_file": str(chunk_path),
        "document": chunk_path.parent.name,
    }

    if text.startswith("---\n"):
        _, metadata_text, content = text.split("---\n", 2)
        for line in metadata_text.splitlines():
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip()
        return Document(page_content=content.strip(), metadata=metadata)

    return Document(page_content=text.strip(), metadata=metadata)


def choose_scope(paths, label):
    print(f"Found {len(paths)} {label}.")
    print(f"First {label[:-1]}: {paths[0]}")
    choice = input("Process [1] first document or [a] all documents? ").strip().lower()

    if choice in {"a", "all", "tous", "tout"}:
        return paths

    return paths[:1]


def get_document_dirs():
    document_dirs = sorted(path for path in CHUNKS_DIR.iterdir() if path.is_dir())
    if not document_dirs:
        raise FileNotFoundError(
            f"No document chunk folders found in {CHUNKS_DIR.resolve()}. "
            "Run step02_create_chunks.py first."
        )

    return choose_scope(document_dirs, "document folders")


def load_chunks(document_dirs):
    chunk_paths = []
    for document_dir in document_dirs:
        chunk_paths.extend(sorted(document_dir.glob("chunk_*.md")))

    if not chunk_paths:
        raise FileNotFoundError("No accepted chunk files found in the selected document folders.")

    return [parse_chunk_file(chunk_path) for chunk_path in chunk_paths]


def reset_chroma_dir():
    if not CHROMA_DIR.exists():
        return

    try:
        shutil.rmtree(CHROMA_DIR)
    except PermissionError as error:
        raise RuntimeError(
            f"Cannot rebuild {CHROMA_DIR}: a Chroma file is locked by another process.\n"
            "Close Streamlit, Python consoles, notebooks, or any process using the vector DB, "
            "then rerun this step."
        ) from error


def main():
    document_dirs = get_document_dirs()
    chunks = load_chunks(document_dirs)

    reset_chroma_dir()

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
    )

    print(f"Indexed {len(chunks)} chunks into {CHROMA_DIR.resolve()}")


if __name__ == "__main__":
    main()
