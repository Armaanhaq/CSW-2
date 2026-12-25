import streamlit as st
from app_model.session import require_login
from app_model.knowledge import CourseKnowledgeBase

st.set_page_config(page_title="Course chatbot | QuakeScope", page_icon="💬", layout="wide")
require_login()
st.title("💬 Course Companion")
st.caption("A local retrieval chatbot grounded only in the course and project notes bundled in this repository. No external AI API is used.")
st.info("Ask about Python topics, Pandas, strings, APIs, the earthquake dataset, or how this application is organised. If the answer is not in the local notes, the assistant will say so.")

if "course_chat" not in st.session_state:
    st.session_state.course_chat = []
knowledge = CourseKnowledgeBase()
for item in st.session_state.course_chat:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])
        if item.get("sources"):
            st.caption("Repository sources: " + " • ".join(item["sources"]))
question = st.chat_input("Ask a question about the course or this project...")
if question:
    st.session_state.course_chat.append({"role":"user","content":question})
    result = knowledge.answer(question)
    st.session_state.course_chat.append({"role":"assistant","content":result["answer"],"sources":result["sources"]})
    st.rerun()
if st.button("Clear conversation"):
    st.session_state.course_chat = []
    st.rerun()
with st.expander("How does this chatbot work?"):
    st.write("It tokenises your question, compares the words with the local JSON knowledge documents, ranks the best matches, and returns their stored explanations. It does not generate new facts or search the internet.")
