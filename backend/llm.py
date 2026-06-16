from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.config import LLM_MODEL, GROQ_API_KEY

def generate_answer(question, context):
    llm = ChatGroq(model=LLM_MODEL, api_key=GROQ_API_KEY)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant. Answer the question using ONLY the context provided."),
        ("user", "Context: {context}\n\nQuestion: {question}")
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"question": question, "context": context})

