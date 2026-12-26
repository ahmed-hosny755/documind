import requests
import streamlit as st

from src.ui import API_URL, require_login

st.title("Ask Documents")
headers = require_login()
messages = st.session_state.setdefault("messages", [])

if st.sidebar.button("Clear chat"):
    messages.clear()

for message in messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask about your documents")

if question:
    with st.chat_message("user"):
        st.write(question)
    try:
        r = requests.post(f"{API_URL}/ask", headers=headers,
                          json={"question": question, "history": messages[-6:]}, timeout=120)
        r.raise_for_status()
        data = r.json()
    except requests.RequestException as error:
        st.error(f"Something went wrong: {error}")
    else:
        with st.chat_message("assistant"):
            st.write(data["answer"])
            with st.expander("Sources"):
                st.caption(f"Searched for: {data['standalone']}")
                for i, s in enumerate(data["sources"], start=1):
                    st.markdown(f"**[{i}]** {s['source']}, page {s['page']}")
                    st.text(s["text"])
        messages += [{"role": "user", "content": question},
                     {"role": "assistant", "content": data["answer"]}]