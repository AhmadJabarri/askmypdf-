# AskMyPDF 📄

A RAG (Retrieval-Augmented Generation) powered application that lets you upload any PDF and have a conversation with it. Built with FastAPI, LangChain, ChromaDB, and Groq LLM.

## What it does

Upload a PDF document and ask questions about it in plain English. The app finds the most relevant parts of your document and uses AI to generate accurate answers — without hallucinating information that isn't there.

## How it works

1. **Upload** — PDF is loaded, split into chunks, and converted to vectors
2. **Store** — Vectors are saved in ChromaDB for fast similarity search
3. **Search** — Your question is vectorized and compared to stored vectors
4. **Answer** — Most relevant chunks + your question are sent to Groq LLM for a human response

## Tech Stack

- **Backend** — FastAPI, LangChain, ChromaDB
- **LLM** — Groq (llama-3.3-70b-versatile)
- **Embeddings** — HuggingFace (all-MiniLM-L6-v2)
- **Frontend** — Streamlit

## Project Structure