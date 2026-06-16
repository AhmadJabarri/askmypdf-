from pydantic import BaseModel
from typing import List

class Message(BaseModel):
    role: str
    content: str

class AnswerRequest(BaseModel):
    question: str
    chat_history: List[Message] = []

class AnswerResponse(BaseModel):
    answer: str
    sources: List[str] = []