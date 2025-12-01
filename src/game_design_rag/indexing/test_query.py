# src/game_design_rag/indexing/test_query.py

from __future__ import annotations

from .embeddings import embed_batch
from .chroma_client import get_chroma_collection


def main():
    collection = get_chroma_collection("game_design_corpus")

    question = "How do charm notches work in Hollow Knight?"
    embedding = embed_batch([question])[0]

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3,
    )

    print("=== IDs ===")
    print(results.get("ids"))
    print("\n=== Metadatas ===")
    print(results.get("metadatas"))
    print("\n=== Documents (snippets) ===")
    for doc in results.get("documents", [[]])[0]:
        print("----")
        print(doc[:400], "...")


if __name__ == "__main__":
    main()
