# src/game_design_rag/api.py

from __future__ import annotations

from typing import List
from datetime import datetime
import uuid
import json

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI

from .indexing.embeddings import embed_batch
from .indexing.chroma_client import get_chroma_collection

# Load env vars (OPENAI_API_KEY from .env)
load_dotenv()

# ---------- FastAPI app ----------
app = FastAPI(title="Game Design RAG API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- OpenAI client ----------
llm_client = OpenAI()
CHAT_MODEL = "gpt-4.1-mini"


# ---------- Pydantic models ----------
class QueryRequest(BaseModel):
    question: str
    top_k: int = 5
    user_id: str | None = None


class Source(BaseModel):
    game: str | None = None
    source: str | None = None
    slug: str | None = None
    chunk_number: int | None = None


class QueryResponse(BaseModel):
    answer: str
    sources: List[Source]


class UserCreateRequest(BaseModel):
    name: str | None = None
    email: str | None = None


class UserResponse(BaseModel):
    user_id: str
    name: str
    email: str | None = None


# ---------- Chroma collections ----------
collection = get_chroma_collection("game_design_corpus")
users_collection = get_chroma_collection("users")


# ---------- Health check ----------
@app.get("/")
def read_root():
    return {"status": "ok", "message": "Game Design RAG backend is running"}


# ---------- LLM helper ----------
def call_llm_with_context(question: str, docs: list[str]) -> str:
    docs = docs[:3]

    context = "\n\n---\n\n".join(docs)
    context = context[:8000]

    system_prompt = (
        "You are a grounded expert game design assistant.\n"
        "You MUST answer using ONLY the information found in the provided context snippets.\n\n"
        "Rules:\n"
        "1) Assume by default the question is game-related (if it mentions game terms).\n"
        "2) If clearly NOT about games, reply EXACTLY:\n"
        "\"Please ask only about game design or closely related topics.\"\n"
        "3) If answer is NOT in the context, reply EXACTLY:\n"
        "\"The answer is not available in the corpus.\"\n"
        "4) Do NOT invent or reference games not found in the context.\n"
        "5) When valid: answer concisely, use bullet points, and be precise.\n"
    )

    user_prompt = (
        "Answer the question ONLY using these context snippets:\n\n"
        f"{context}\n\n"
        f"User question:\n{question}\n"
    )

    resp = llm_client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.0,
    )

    return resp.choices[0].message.content.strip()


# ---------- Create / save user ----------
@app.post("/user", response_model=UserResponse)
def create_user(payload: UserCreateRequest) -> UserResponse:
    name = (payload.name or "").strip()
    email = (payload.email or "").strip() or None

    if not name and email:
        name = email.split("@")[0]

    if not name:
        short_id = uuid.uuid4().hex[:8]
        name = f"Guest-{short_id}"

    user_id = uuid.uuid4().hex

    doc_text = f"User profile for GameDesign.AI: name={name}, email={email or ''}"

    # Chroma does NOT allow None metadata values → normalize to empty string
    email_str = email or ""

    metadata = {
        "type": "user",
        "user_id": user_id,
        "name": name,
        "email": email_str,
        "created_at": datetime.utcnow().isoformat() + "Z",
    }

    users_collection.add(
        ids=[user_id],
        documents=[doc_text],
        metadatas=[metadata],
    )

    return UserResponse(user_id=user_id, name=name, email=email)


# ---------- Log query ----------
def log_query_to_chroma(
    user_id: str | None,
    question: str,
    answer: str,
    sources: List[Source],
) -> None:
    try:
        query_doc_id = uuid.uuid4().hex

        doc_text = f"User query: {question}\nAnswer: {answer}"

        metadata = {
            "type": "query",
            # normalize None → "" to keep Chroma happy
            "user_id": user_id or "",
            "question": question,
            "answer": answer,
            "sources_json": json.dumps([s.dict() for s in sources], ensure_ascii=False),
            "created_at": datetime.utcnow().isoformat() + "Z",
        }

        users_collection.add(
            ids=[query_doc_id],
            documents=[doc_text],
            metadatas=[metadata],
        )
    except Exception as e:
        print(f"[log] Failed to log query to Chroma: {e}")


# ---------- Main RAG endpoint ----------
@app.post("/query", response_model=QueryResponse)
def query_rag(payload: QueryRequest) -> QueryResponse:
    question = payload.question.strip()
    if not question:
        return QueryResponse(
            answer="Please provide a non-empty question.",
            sources=[],
        )

    query_embedding = embed_batch([question])[0]

    n_results = min(payload.top_k, 10)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]

    if not docs:
        answer_text = "I could not find any relevant information in the corpus."
        log_query_to_chroma(payload.user_id, question, answer_text, [])
        return QueryResponse(
            answer=answer_text,
            sources=[],
        )

    answer_text = call_llm_with_context(question, docs)

    sources: List[Source] = []
    for m in metas:
        sources.append(
            Source(
                game=m.get("game"),
                source=m.get("source"),
                slug=m.get("slug"),
                chunk_number=m.get("chunk_number"),
            )
        )

    log_query_to_chroma(payload.user_id, question, answer_text, sources)

    return QueryResponse(answer=answer_text, sources=sources)
