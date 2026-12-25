"""Streamlit session state helpers."""
import streamlit as st

def init_session():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.username = ""

def log_in(username):
    st.session_state.logged_in = True
    st.session_state.username = username

def log_out():
    st.session_state.logged_in = False
    st.session_state.username = ""

def require_login():
    init_session()
    if not st.session_state.logged_in:
        st.warning("Please create an account or log in from the Home page first.")
        st.stop()
    st.sidebar.caption(f"Signed in as **{st.session_state.username}**")
