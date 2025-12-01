# game-design-rag

This project contains a structured RAG corpus and processing pipeline
for building an AI-powered game design assistant.

Folder layout:
- src/            → Python code (scrapers, cleaners, chunkers, indexers)
- data/raw/       → raw scraped HTML/text per game (wiki, patch notes, devlogs)
- data/cleaned/   → cleaned plain-text versions of the raw data
- data/chunks/    → final chunked text + metadata ready for RAG
- notebooks/      → Jupyter notebooks for exploration and debugging
