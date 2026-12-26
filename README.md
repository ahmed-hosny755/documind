# 📚 DocuMind

![Tests](https://github.com/ahmed-hosny755/documind/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.13-blue)

An internal knowledge assistant for companies: employees ask questions in plain language and get answers from company PDFs, with the **file name and page number** of each source.
## 🖼️ Screenshots

### Ask questions with sources
![Chat](screenshots/chat.png)

### Upload documents
![Upload](screenshots/upload.png)

### API docs
![API](screenshots/api.png)
## ✨ Features

- **Document Q&A (RAG):** PDF ingestion, overlapping chunks and semantic search with ChromaDB
- **Conversational:** follow-up questions are rewritten into standalone questions
- **Role-based access:** admins upload and ask, employees only ask
- **REST API:** FastAPI backend, separate from the Streamlit UI
- **Quality checks:** evaluation script, request logging and CI tests
- **Web search assistant:** a separate page that answers from DuckDuckGo results

## 🏗️ Architecture

```mermaid
flowchart LR
  U[User] --> UI[Streamlit UI]
  UI --> API[FastAPI]
  API --> S[(SQLite: users and sessions)]
  API --> V[(ChromaDB: document chunks)]
  API --> L[LLM on Groq]
  UI --> W[Web search page]
  W --> D[DuckDuckGo]
  W --> L
```

## 🧰 Tech Stack

Python · FastAPI · Streamlit · ChromaDB · SQLite · OpenAI SDK (Groq) · pytest · Docker · GitHub Actions

## 📁 Project Structure

```
├── app.py              # Web search page (Streamlit entry point)
├── api.py              # FastAPI backend
├── pages/              # Documents and Ask Documents pages
├── src/                # Auth, documents, vector store, LLM, config
├── tests/              # Unit tests
├── evaluate.py         # RAG evaluation
├── create_user.py      # Create admin / employee accounts
└── docker-compose.yml
```

## 🚀 Getting Started

You need Python 3.13 and a free [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/ahmed-hosny755/documind.git
cd documind
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env          # macOS/Linux: cp
# add your key to .env
python create_user.py
```

Run in two terminals:

```bash
uvicorn api:app --reload
streamlit run app.py
```

UI: http://localhost:8501 · API docs: http://localhost:8000/docs

### With Docker

```bash
docker compose up --build
docker compose exec api python create_user.py
```

## 🔌 API

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/health` | Public | Service status |
| POST | `/login` | Public | Returns a token (valid 8 hours) |
| POST | `/documents` | Admin | Upload and index a PDF |
| POST | `/ask` | Logged in | Ask a question with chat history |

## 📊 Evaluation

Initial test on a 3-page fictional handbook:

| Metric | Result |
|---|---|
| Retrieval top-1 (answerable questions) | 5/5 |
| Correct answers, including one unanswerable (manually reviewed) | 6/6 |

Run it with `python evaluate.py` after uploading the sample handbook.

## 🔒 Security Notes

Passwords are salted and hashed with PBKDF2, and session tokens are stored hashed. The web search page does not require login, and there is no login rate limiting yet, so do not expose the app publicly as is.

## 🗺️ Roadmap

- Larger evaluation set
- Multilingual embeddings for Arabic documents
- Persistent chat history
- Login rate limiting

## 👤 Author

**Ahmed Hosny** · [GitHub](https://github.com/ahmed-hosny755)
