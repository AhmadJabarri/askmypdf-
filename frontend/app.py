import streamlit as st
import requests

API_BASE_URL = "http://127.0.0.1:8000/rag"

if "history" not in st.session_state:
    st.session_state["history"] = []
if "pdf_uploaded" not in st.session_state:
    st.session_state["pdf_uploaded"] = False

st.title("RAG Document Assistant")

with st.sidebar:
    if st.button("New Chat"):
        st.session_state["history"] = []
        st.session_state["pdf_uploaded"] = False
        requests.post(f"{API_BASE_URL}/reset")
        st.rerun()

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")
if uploaded_file and not st.session_state["pdf_uploaded"]:
    with st.spinner("Processing..."):
        files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
        response = requests.post(f"{API_BASE_URL}/upload", files=files)
        st.session_state["pdf_uploaded"] = True
        st.success("PDF processed!")

for item in st.session_state["history"]:
    with st.chat_message("user"):
        st.write(item["question"])
    with st.chat_message("assistant"):
        st.write(item["answer"])

query = st.chat_input("Ask a question...")
if query:
    with st.chat_message("user"):
        st.write(query)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            chat_history = [
                {"role": "user", "content": item["question"]}
                for item in st.session_state["history"]
            ]
            payload = {"question": query, "chat_history": chat_history}
            result = requests.post(f"{API_BASE_URL}/answer", json=payload).json()
            answer = result.get("answer", "Sorry, I couldn't find that information.")
            st.write(answer)
    st.session_state["history"].append({"question": query, "answer": answer})