import streamlit as st
from pathlib import Path
from src.document_processor import extract_pages, chunk_pages
from src.vector_store import build_index, search_index
from src.rag_chain import generate_answer
import os
from dotenv import load_dotenv

load_dotenv()

def get_groq_api_key():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except (KeyError, FileNotFoundError):
            api_key = None

    return api_key

GROQ_API_KEY = get_groq_api_key()

if not GROQ_API_KEY:
    st.error("Groq API key missing. Please configure Streamlit Secrets.")
    st.stop()

st.set_page_config(page_title="College Document Assistant", page_icon="🎓", layout="wide")
st.title("🎓 College Document RAG Chatbot")
st.caption("Ask questions from your uploaded college documents and view the supporting source pages.")

if "index" not in st.session_state:
    st.session_state.index = None
if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "chat" not in st.session_state:
    st.session_state.chat = []

with st.sidebar:
    st.header("1. Upload documents")
    uploads = st.file_uploader("Upload college PDF files", type=["pdf"], accept_multiple_files=True)
    if st.button("Process documents", type="primary", disabled=not uploads):
        all_pages = []
        for uploaded in uploads:
            pages = extract_pages(uploaded.getvalue(), uploaded.name)
            all_pages.extend(pages)
        chunks = chunk_pages(all_pages)
        if not chunks:
            st.error("No readable text found. Check whether the PDFs contain selectable text.")
        else:
            with st.spinner("Creating searchable document index..."):
                index = build_index(chunks)
            st.session_state.index = index
            st.session_state.chunks = chunks
            st.session_state.chat = []
            st.success(f"Processed {len(uploads)} PDF(s) into {len(chunks)} text chunks.")

    st.divider()
    st.caption("Securely configured Groq API key is required to generate AI answers.")

if st.session_state.index is None:
    st.info("Upload one or more college PDF documents in the sidebar, then click **Process documents**.")
    st.markdown("""
    **Suggested documents**
    - College handbook
    - Admission and fee structure PDF
    - Academic calendar
    - Examination regulations
    - Department/course information
    """)
else:
    for item in st.session_state.chat:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    question = st.chat_input("Ask about admission, fees, exams, courses, rules...")
    if question:
        st.session_state.chat.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching documents and preparing an answer..."):
                matches = search_index(st.session_state.index, st.session_state.chunks, question, top_k=4)
                answer = generate_answer(question, matches)
            st.markdown(answer)
            if matches:
                with st.expander("View supporting sources"):
                    for i, match in enumerate(matches, start=1):
                        st.markdown(f"**{i}. {match['source']} — page {match['page']}**")
                        st.write(match["text"][:1200])
        st.session_state.chat.append({"role": "assistant", "content": answer})
