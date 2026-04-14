import subprocess
import sys


STEPS = [
    "step01_convert_pdfs_to_markdown.py",
    "step02_create_chunks.py",
    "step03_index_chunks_to_chroma.py",
    "step04_verify_chroma_db.py",
]


def choose_scope():
    choice = input("Run pipeline on [1] first document or [a] all documents? ").strip().lower()
    if choice in {"a", "all", "tous", "tout"}:
        return "a"

    return "1"


def run_step(script_name, scope):
    print(f"\n=== Running {script_name} ===")
    result = subprocess.run(
        [sys.executable, script_name],
        input=f"{scope}\n",
        text=True,
    )

    if result.returncode != 0:
        raise SystemExit(f"{script_name} failed with exit code {result.returncode}")


def main():
    scope = choose_scope()

    for script_name in STEPS:
        run_step(script_name, scope)

    print("\nPipeline completed.")


if __name__ == "__main__":
    main()
