import requests
import streamlit as st

from src.ui import API_URL, require_login

st.title("Documents")
headers = require_login()

if st.session_state.role != "admin":
    st.info("Only admins can upload documents.")
    st.stop()

files = st.file_uploader("Upload PDF files", type="pdf", accept_multiple_files=True)

if st.button("Index files") and files:
    for file in files:
        try:
            r = requests.post(f"{API_URL}/documents", headers=headers,
                              files={"file": (file.name, file.getvalue(), "application/pdf")},
                              timeout=300)
            r.raise_for_status()
            st.success(f"{file.name}: {r.json()['chunks']} chunks")
        except requests.RequestException as error:
            st.error(f"{file.name}: {error}")