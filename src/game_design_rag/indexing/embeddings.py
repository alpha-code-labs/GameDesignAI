# src/game_design_rag/indexing/embeddings.py

from __future__ import annotations

import os
from typing import List

from dotenv import load_dotenv
from openai import OpenAI

# Load .env so OPENAI_API_KEY is available
load_dotenv()

# Initialize OpenAI client (uses OPENAI_API_KEY env variable)
_client = OpenAI()

# You can change this later if you want a different embedding model
EMBEDDING_MODEL = "text-embedding-3-large"


def embed_batch(texts: List[str]) -> List[List[float]]:
    """
    Given a list of texts, return a list of embedding vectors.

    Uses OpenAI embeddings. Assumes OPENAI_API_KEY is set in the environment.
    """
    if not texts:
        return []

    # OpenAI v1 API expects 'input' to be a list[str]
    resp = _client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts,
    )

    # resp.data is a list of objects with .embedding
    embeddings = [item.embedding for item in resp.data]
    return embeddings
