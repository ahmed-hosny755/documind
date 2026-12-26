from fastapi import Depends, FastAPI, HTTPException, UploadFile
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from src.auth import get_user, init_auth, login
from src.documents import chunk_pages, extract_pages
from src.llm import ask_llm, condense_question
from src.store import add_chunks, get_collection, search_chunks

app = FastAPI(title="DocuMind API")
bearer = HTTPBearer()
init_auth()


class LoginRequest(BaseModel):
    username: str
    password: str


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    history: list[dict[str, str]] = []


def current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer)):
    user = get_user(credentials.credentials)
    if not user:
        raise HTTPException(401, "Invalid or expired token.")
    return user


def admin_user(user: dict = Depends(current_user)):
    if user["role"] != "admin":
        raise HTTPException(403, "Admins only.")
    return user


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/login")
def log_in(request: LoginRequest):
    token = login(request.username, request.password)
    if not token:
        raise HTTPException(401, "Wrong username or password.")
    return {"token": token, "role": get_user(token)["role"]}


@app.post("/documents")
def upload_document(file: UploadFile, user: dict = Depends(admin_user)):
    try:
        chunks = chunk_pages(extract_pages(file.file), file.filename)
    except Exception:
        raise HTTPException(400, "Could not read this PDF.")
    if not chunks:
        raise HTTPException(400, "No text found. It may be a scanned PDF.")
    add_chunks(chunks, get_collection())
    return {"file": file.filename, "chunks": len(chunks)}


@app.post("/ask")
def ask(request: AskRequest, user: dict = Depends(current_user)):
    standalone = condense_question(request.history[-6:], request.question)
    sources = search_chunks(standalone, get_collection())
    if not sources:
        raise HTTPException(404, "Upload a document first.")
    context = "\n\n".join(
        f"[{i}] {s['source']}, page {s['page']}\n{s['text']}"
        for i, s in enumerate(sources, start=1)
    )
    return {"answer": ask_llm(standalone, context), "standalone": standalone, "sources": sources}


import logging
import time

logger = logging.getLogger("documind")
logger.setLevel(logging.INFO)
handler = logging.FileHandler("app.log", encoding="utf-8")
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
logger.addHandler(handler)


@app.middleware("http")
async def log_requests(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    logger.info("%s %s %s %.2fs", request.method, request.url.path,
                response.status_code, time.perf_counter() - start)
    return response