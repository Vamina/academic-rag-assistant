from pathlib import Path

from langchain_chroma import Chroma


CHROMA_DIR = "./data_step03"
OUTPUT_DIR = Path("data_step04_verification")
OUTPUT_FILE = OUTPUT_DIR / "data_step04_chunks_export.txt"


def format_metadata(metadata):
    if not metadata:
        return "No metadata"

    return "\n".join(f"{key}: {value}" for key, value in sorted(metadata.items()))


def main():
    vector_db = Chroma(persist_directory=CHROMA_DIR)

    data = vector_db.get()
    ids = data.get("ids", [])
    documents = data.get("documents", [])
    metadatas = data.get("metadatas", [])

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_FILE

    with output_path.open("w", encoding="utf-8") as file:
        file.write("CHROMA DATABASE CHECK\n")
        file.write(f"Database: {CHROMA_DIR}\n")
        file.write(f"Total chunks: {len(ids)}\n")
        file.write("=" * 80 + "\n\n")

        for index, chunk_id in enumerate(ids, start=1):
            document = documents[index - 1] if index - 1 < len(documents) else ""
            metadata = metadatas[index - 1] if index - 1 < len(metadatas) else {}

            file.write(f"CHUNK {index}/{len(ids)}\n")
            file.write(f"ID: {chunk_id}\n")
            file.write("METADATA:\n")
            file.write(format_metadata(metadata))
            file.write("\n\nCONTENT:\n")
            file.write(document or "")
            file.write("\n\n")
            file.write("-" * 80 + "\n\n")

    print(f"Exported {len(ids)} chunks to {output_path.resolve()}")


if __name__ == "__main__":
    main()
