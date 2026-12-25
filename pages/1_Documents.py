import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.title("Documents")
files = st.file_uploader("Upload PDF files", type="pdf", accept_multiple_files=True)

if st.button("Index files") and files:
    for file in files:
        try:
            r = requests.post(f"{API_URL}/documents",
                              files={"file": (file.name, file.getvalue(), "application/pdf")},
                              timeout=300)
            r.raise_for_status()
            st.success(f"{file.name}: {r.json()['chunks']} chunks")
        except requests.RequestException as error:
            st.error(f"{file.name}: {error}")