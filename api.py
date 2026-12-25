from fastapi import FastAPI, HTTPException, UploadFile
from pydantic import BaseModel, Field

from src.documents import chunk_pages, extract_pages
from src.llm import ask_llm, condense_question
from src.store import add_chunks, get_collection, search_chunks

app = FastAPI(title="DocuMind API")


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    history: list[dict[str, str]] = []


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/documents")
def upload_document(file: UploadFile):
    try:
        chunks = chunk_pages(extract_pages(file.file), file.filename)
    except Exception:
        raise HTTPException(400, "Could not read this PDF.")
    if not chunks:
        raise HTTPException(400, "No text found. It may be a scanned PDF.")
    add_chunks(chunks, get_collection())
    return {"file": file.filename, "chunks": len(chunks)}


@app.post("/ask")
def ask(request: AskRequest):
    standalone = condense_question(request.history[-6:], request.question)
    sources = search_chunks(standalone, get_collection())
    if not sources:
        raise HTTPException(404, "Upload a document first.")
    context = "\n\n".join(
        f"[{i}] {s['source']}, page {s['page']}\n{s['text']}"
        for i, s in enumerate(sources, start=1)
    )
    return {"answer": ask_llm(standalone, context), "standalone": standalone, "sources": sources}