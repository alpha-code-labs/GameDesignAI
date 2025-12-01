# src/game_design_rag/indexing/build_chroma_index.py

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any, Iterable, List

from .embeddings import embed_batch
from .chroma_client import get_chroma_collection, get_project_root

BATCH_SIZE = 64  # you can tune this


def load_metadata(metadata_path: Path) -> Dict[str, Dict[str, Any]]:
    """
    Load metadata.jsonl into a dict keyed by id.

    Each line of metadata.jsonl looks like:
      {"id": "hollow_knight_wiki_charms_0",
       "game": "Hollow Knight",
       "source": "wiki",
       "slug": "charms",
       "chunk_number": 0}
    """
    meta_by_id: Dict[str, Dict[str, Any]] = {}

    with metadata_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            record = json.loads(line)
            cid = record["id"]

            # Store only the fields we care about
            meta_by_id[cid] = {
                "game": record.get("game"),
                "source": record.get("source"),
                "slug": record.get("slug"),
                "chunk_number": record.get("chunk_number"),
            }

    print(f"[metadata] Loaded {len(meta_by_id)} metadata entries")
    return meta_by_id


def iter_chunks(
    chunks_path: Path,
    meta_by_id: Dict[str, Dict[str, Any]],
) -> Iterable[Dict[str, Any]]:
    """
    Stream chunks.jsonl, join with metadata by id, and yield unified records.

    Each line of chunks.jsonl looks like:
      {"id": "hollow_knight_wiki_charms_0", "text": "..."}
    """
    missing_meta_count = 0

    with chunks_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            record = json.loads(line)
            cid = record["id"]
            text = record.get("text", "")

            # Light cleanup: skip totally empty text
            if not text or not text.strip():
                continue

            metadata = meta_by_id.get(cid)
            if metadata is None:
                # You can choose to skip or include with empty metadata
                missing_meta_count += 1
                metadata = {}

            yield {
                "id": cid,
                "text": text,
                "metadata": metadata,
            }

    if missing_meta_count:
        print(f"[chunks] Warning: {missing_meta_count} chunks had no metadata")


def flush_batch(collection, batch: List[Dict[str, Any]]) -> None:
    """Embed and insert a batch of records into Chroma."""
    if not batch:
        return

    ids = [r["id"] for r in batch]
    texts = [r["text"] for r in batch]
    metadatas = [r["metadata"] for r in batch]

    # Call OpenAI embeddings in one go
    embeddings = embed_batch(texts)

    # Insert into Chroma
    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"[chroma] Inserted {len(ids)} records (total so far batch flush)")


def build_index() -> None:
    """Main function to build the Chroma index from chunks + metadata."""
    project_root = get_project_root()

    chunks_path = project_root / "data" / "chunks" / "chunks.jsonl"
    metadata_path = project_root / "data" / "chunks" / "metadata.jsonl"

    if not chunks_path.exists():
        raise FileNotFoundError(f"chunks.jsonl not found at {chunks_path}")
    if not metadata_path.exists():
        raise FileNotFoundError(f"metadata.jsonl not found at {metadata_path}")

    print(f"[paths] chunks:   {chunks_path}")
    print(f"[paths] metadata: {metadata_path}")

    meta_by_id = load_metadata(metadata_path)
    collection = get_chroma_collection("game_design_corpus")

    batch: List[Dict[str, Any]] = []
    total_count = 0

    for rec in iter_chunks(chunks_path, meta_by_id):
        batch.append(rec)
        total_count += 1

        if len(batch) >= BATCH_SIZE:
            flush_batch(collection, batch)
            batch = []

    if batch:
        flush_batch(collection, batch)

    print(f"[done] Indexed {total_count} records into Chroma")


if __name__ == "__main__":
    build_index()
