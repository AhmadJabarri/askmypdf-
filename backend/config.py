from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
CHROMA_PATH = "temp/chroma_db"
LLM_MODEL = "llama-3.3-70b-versatile"