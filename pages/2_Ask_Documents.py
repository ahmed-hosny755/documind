import streamlit as st

import requests

API_URL = "http://127.0.0.1:8000"

st.title("Ask Documents")
question = st.text_input("Ask about your documents:")

if st.button("Ask") and question.strip():
    try:
        r = requests.post(f"{API_URL}/ask",
                          json={"question": question,
                                "history": st.session_state.messages[-6:]},
                          timeout=120)
        r.raise_for_status()
        data = r.json()
        answer, standalone, chunks = data["answer"], data["standalone"], data["sources"]
    except requests.RequestException as error:
        st.error(f"Something went wrong: {error}")
    else:
        st.write(answer)
        st.subheader("Sources")
        for i, c in enumerate(chunks, start=1):
            st.markdown(f"**[{i}]** {c['source']}, page {c['page']}")
            st.text(c["text"])