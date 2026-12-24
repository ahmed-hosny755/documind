import streamlit as st

from src.database import get_history, init_db, save_query
from src.llm import ask_llm, build_context
from src.search import search_web

st.set_page_config(page_title="Grounded AI Assistant", page_icon="🤖", layout="wide")
st.title("Grounded AI Assistant")
init_db()

question = st.text_input("Enter your question:")

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Searching and thinking..."):
                results = search_web(question)
                context = build_context(results)
                answer = ask_llm(question, context) if results else "I don't know."
        except Exception as error:
            st.error(f"Something went wrong: {error}")
        else:
            save_query(question, answer, [r["url"] for r in results])
            st.subheader("Answer")
            st.write(answer)
            st.subheader("Sources")
            for i, r in enumerate(results, start=1):
                st.markdown(f"{i}. [{r['title']}]({r['url']})")
            with st.expander("Retrieved context"):
                st.text(context)

st.sidebar.title("Query History")
for q, a, sources in get_history():
    with st.sidebar.expander(q):
        st.write(a)
        for url in sources:
            st.write(url)
