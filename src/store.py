import chromadb
import os

DB_PATH = os.getenv("CHROMA_PATH", "chroma_db")


def get_collection(path=DB_PATH):
    client = chromadb.PersistentClient(path=path)
    return client.get_or_create_collection("documents", metadata={"hnsw:space": "cosine"})


def add_chunks(chunks, collection):
    source = chunks[0]["source"]
    collection.delete(where={"source": source})
    collection.add(
        ids=[f"{source}-{i}" for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )


def search_chunks(question, collection, k=3):
    if collection.count() == 0:
        return []
    result = collection.query(query_texts=[question], n_results=min(k, collection.count()))
    return [
        {"text": text, **meta}
        for text, meta in zip(result["documents"][0], result["metadatas"][0])
    ]