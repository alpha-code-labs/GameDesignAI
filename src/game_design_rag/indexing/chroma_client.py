# src/game_design_rag/indexing/chroma_client.py

from __future__ import annotations

from pathlib import Path

import chromadb
from chromadb.config import Settings


def get_project_root() -> Path:
    """
    Resolve the project root directory (GAME-RAG) based on this file's location.

    This file is expected to live in:
        GAME-RAG/src/game_design_rag/indexing/chroma_client.py

    parents[0] -> indexing
    parents[1] -> game_design_rag
    parents[2] -> src
    parents[3] -> GAME-RAG (root)
    """
    return Path(__file__).resolve().parents[3]


def get_chroma_collection(collection_name: str = "game_design_corpus"):
    """
    Return a persistent Chroma collection stored under:
        <PROJECT_ROOT>/data/chroma/
    """
    project_root = get_project_root()
    chroma_path = project_root / "data" / "chroma"
    chroma_path.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(
        path=str(chroma_path),
        settings=Settings(allow_reset=True),
    )

    collection = client.get_or_create_collection(name=collection_name)
    return collection
