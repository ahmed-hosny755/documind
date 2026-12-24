# Grounded AI Assistant

A small Retrieval-Augmented Generation (RAG) app: it searches the web with DuckDuckGo,
asks an LLM to answer from those results only, cites its sources, and keeps history in SQLite.

**Stack:** Python, Streamlit, ddgs, OpenAI SDK (Groq endpoint), SQLite

## Structure
- `app.py`: Streamlit UI
- `src/`: config, search, LLM and database modules
- `tests/`: unit tests

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
cp .env.example .env          # then add your API key
streamlit run app.py
```

## Tests
```bash
pip install pytest
python -m pytest
```

## Limitations
Answers rely on short search snippets; no embeddings or vector store yet.
