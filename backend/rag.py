from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from backend.config import CHROMA_PATH


def load_pdf(path):
    loader = PyPDFLoader(path)
    pages = loader.load()
    return pages


def split_chunks(pages):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(pages)
    return chunks

def store_embeddings(chunks):
    embeddings = HuggingFaceEmbeddings(model_name ="all-MiniLM-L6-v2")
    db = Chroma.from_documents(chunks, embeddings, persist_directory=CHROMA_PATH)
    return db

def search(query, db):
    result = db.similarity_search(query, k = 3)
    return result