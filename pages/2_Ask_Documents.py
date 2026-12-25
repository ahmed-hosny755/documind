import streamlit as st

from src.llm import ask_llm
from src.store import get_collection, search_chunks

st.title("Ask Documents")
question = st.text_input("Ask about your documents:")

if st.button("Ask") and question.strip():
    try:
        chunks = search_chunks(question, get_collection())
        if not chunks:
            st.warning("Upload a document first.")
            st.stop()
        context = "\n\n".join(
            f"[{i}] {c['source']}, page {c['page']}\n{c['text']}"
            for i, c in enumerate(chunks, start=1)
        )
        answer = ask_llm(question, context)
    except Exception as error:
        st.error(f"Something went wrong: {error}")
    else:
        st.write(answer)
        st.subheader("Sources")
        for i, c in enumerate(chunks, start=1):
            st.markdown(f"**[{i}]** {c['source']}, page {c['page']}")
            st.text(c["text"])