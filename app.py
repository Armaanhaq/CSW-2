"""Earthquake Intelligence Explorer — Streamlit entry point."""
from pathlib import Path
import streamlit as st
from app_model.db import connect_database
from app_model.users import register_user, login_user
from app_model.session import init_session, log_in, log_out
from app_model.data import load_dataset
from app_model.analytics import headline_metrics

st.set_page_config(page_title="QuakeScope | Earthquake Intelligence", page_icon="🌍", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background: radial-gradient(circle at 85% 0%, #18324a 0, #0b1725 34%, #08111c 75%); color:#edf4fa;}
.block-container {padding-top:2rem; max-width:1400px;}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif; color:#f3f7fb;}
[data-testid="stMetric"] {background:rgba(24,47,68,.72); border:1px solid rgba(130,180,210,.18); padding:18px; border-radius:16px;}
[data-testid="stSidebar"] {background:#0c1a29; border-right:1px solid rgba(130,180,210,.15);}
.stButton>button, .stFormSubmitButton>button {border-radius:10px; border:1px solid #38bdf8; background:#0e7490; color:white; font-weight:600;}
.hero {padding:28px 32px; border-radius:22px; background:linear-gradient(115deg,rgba(14,116,144,.35),rgba(30,64,95,.5)); border:1px solid rgba(125,211,252,.25); margin-bottom:20px;}
.hero-kicker {color:#7dd3fc; font-size:12px; font-weight:700; letter-spacing:2px; text-transform:uppercase;}
.hero h1 {font-size:38px; margin:8px 0 4px 0;}
.hero p {color:#c2d5e4; max-width:760px; font-size:15px;}
.small-note {color:#9fb5c7; font-size:12px;}
</style>
""", unsafe_allow_html=True)

init_session()
conn = connect_database()

st.markdown("<div class='hero'><div class='hero-kicker'>DATA • DISCOVERY • INSIGHT</div><h1>QuakeScope</h1><p>Earthquake Intelligence Explorer — explore event patterns, compare regional profiles, and ask a course-grounded assistant how the project works.</p></div>", unsafe_allow_html=True)

if st.session_state.logged_in:
    try:
        data = load_dataset("earthquakes_enriched.csv")
        metrics = headline_metrics(data)
    except Exception:
        metrics = {"events":0,"average_magnitude":0,"maximum_magnitude":0,"tsunami_events":0}
    st.write(f"Welcome back, **{st.session_state.username}**. Your workspace is ready.")
    a,b,c,d = st.columns(4)
    a.metric("Earthquake events", f"{metrics['events']:,}")
    b.metric("Average magnitude", metrics["average_magnitude"])
    c.metric("Largest magnitude", metrics["maximum_magnitude"])
    d.metric("Tsunami flags", metrics["tsunami_events"])
    st.subheader("Explore your workspace")
    x,y,z = st.columns(3)
    with x:
        st.markdown("### 📈 Analytics\nCompare magnitudes, depths and regional patterns.")
        st.page_link("pages/1_Analytics.py", label="Open analytics →")
    with y:
        st.markdown("### 🗂️ Data explorer\nSearch, filter and download event records.")
        st.page_link("pages/2_Data_Explorer.py", label="Explore records →")
    with z:
        st.markdown("### 💬 Course chatbot\nAsk questions grounded in the included course notes.")
        st.page_link("pages/3_Course_Chatbot.py", label="Ask the assistant →")
    st.caption("Use the navigation menu on the left for regional insights and the dataset lab.")
    if st.sidebar.button("Log out"):
        log_out()
        st.rerun()
else:
    st.write("Sign in to open the dashboard, dataset tools and repository-only chatbot. Create a local demo account below if this is your first run.")
    login_tab, register_tab = st.tabs(["Log in", "Create account"])
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in", use_container_width=True)
        if submitted:
            ok, result = login_user(conn, username, password)
            if ok:
                log_in(result)
                st.rerun()
            else:
                st.error(result)
    with register_tab:
        with st.form("register_form"):
            new_username = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Create account", use_container_width=True)
        if registered:
            if new_password != confirm:
                st.error("The passwords do not match.")
            else:
                ok, message = register_user(conn, new_username, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

st.sidebar.markdown("---")
st.sidebar.markdown("**QUAKESCOPE**")
st.sidebar.caption("Local course project • Offline course chatbot")
st.sidebar.caption("Dataset: supplied USGS earthquake events")
conn.close()
