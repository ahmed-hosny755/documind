import requests
import streamlit as st
import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


def require_login():
    if "token" not in st.session_state:
        with st.form("login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            try:
                r = requests.post(f"{API_URL}/login",
                                  json={"username": username, "password": password}, timeout=30)
                r.raise_for_status()
                st.session_state.update(r.json())
                st.rerun()
            except requests.RequestException:
                st.error("Login failed. Check your details and that the API is running.")
        st.stop()

    if st.sidebar.button("Log out"):
        st.session_state.clear()
        st.rerun()
    return {"Authorization": f"Bearer {st.session_state.token}"}