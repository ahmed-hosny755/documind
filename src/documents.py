from pypdf import PdfReader


def extract_pages(file):
    reader = PdfReader(file)
    return [(number, page.extract_text() or "") for number, page in enumerate(reader.pages, start=1)]


def chunk_text(text, size=1000, overlap=200):
    if not 0 <= overlap < size:
        raise ValueError("overlap must be between 0 and size - 1")
    text = " ".join(text.split())
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks


def chunk_pages(pages, source):
    return [
        {"source": source, "page": number, "text": chunk}
        for number, text in pages
        for chunk in chunk_text(text)
    ]