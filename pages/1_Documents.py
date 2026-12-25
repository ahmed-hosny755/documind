import streamlit as st

from src.documents import chunk_pages, extract_pages

from src.store import add_chunks, get_collection

st.title("Documents")
files = st.file_uploader("Upload PDF files", type="pdf", accept_multiple_files=True)

for file in files:
    try:
        chunks = chunk_pages(extract_pages(file), file.name)
    except Exception as error:
        st.error(f"Could not read {file.name}: {error}")
        continue

    if not chunks:
        st.warning(f"No text found in {file.name}. It may be a scanned PDF.")
        continue

    st.success(f"{file.name}: {len(chunks)} chunks")
    add_chunks(chunks, get_collection())
    with st.expander("Preview first 3 chunks"):
        for chunk in chunks[:3]:
            st.caption(f"Page {chunk['page']}")
            st.text(chunk["text"])