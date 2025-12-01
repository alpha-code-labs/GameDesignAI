import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

CLEAN_DIR = BASE_DIR / "data" / "cleaned" / "super_meat_boy" / "patch_notes"
CHUNKS_DIR = BASE_DIR / "data" / "chunks"
CHUNKS_DIR.mkdir(parents=True, exist_ok=True)

CHUNKS_FILE = CHUNKS_DIR / "chunks.jsonl"
META_FILE = CHUNKS_DIR / "metadata.jsonl"

MAX_LINES = 3000
MAX_CHARS_PER_CHUNK = 1200


def chunk_text_lines(lines):
    chunks = []
    buffer = ""

    for line in lines:
        if len(buffer) + len(line) < MAX_CHARS_PER_CHUNK:
            buffer += line + "\n"
        else:
            chunks.append(buffer.strip())
            buffer = line + "\n"

    if buffer.strip():
        chunks.append(buffer.strip())

    return chunks


def process_super_meat_boy_patchnotes():
    with open(CHUNKS_FILE, "a", encoding="utf-8") as chunk_out, \
         open(META_FILE, "a", encoding="utf-8") as meta_out:

        for file in CLEAN_DIR.glob("*.txt"):
            slug = file.stem  # e.g. steam_patchnotes, pcgamingwiki_changelog

            lines = []
            with file.open("r", encoding="utf-8", errors="ignore") as f:
                for i, line in enumerate(f):
                    if i > MAX_LINES:
                        break
                    lines.append(line.strip())

            chunks = chunk_text_lines(lines)

            for i, chunk in enumerate(chunks):
                chunk_id = f"super_meat_boy_patchnotes_{slug}_{i}"

                # chunk text
                chunk_out.write(json.dumps({
                    "id": chunk_id,
                    "text": chunk
                }) + "\n")

                # metadata
                meta_out.write(json.dumps({
                    "id": chunk_id,
                    "game": "Super Meat Boy",
                    "source": "patch_notes",
                    "slug": slug,
                    "chunk_number": i
                }) + "\n")

            print(f"✔ {slug}: {len(chunks)} chunks")


if __name__ == "__main__":
    process_super_meat_boy_patchnotes()
