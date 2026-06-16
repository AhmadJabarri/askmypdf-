from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.api.schemas import AnswerRequest, AnswerResponse
from backend.rag import search, store_embeddings, split_chunks, load_pdf
from backend.llm import generate_answer
import os
import shutil

router = APIRouter()
db = None

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    global db
    try:
        if os.path.exists("temp/chroma_db"):
            shutil.rmtree("temp/chroma_db")
        
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        pages = load_pdf(temp_path)
        chunks = split_chunks(pages)
        db = store_embeddings(chunks)
        os.remove(temp_path)
        return {"message": "File processed successfully!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/answer", response_model=AnswerResponse)
async def get_answer(request: AnswerRequest):
    global db
    if db is None:
        return AnswerResponse(answer="Please upload a PDF first.", sources=[])
    results = search(request.question, db)
    context = "\n\n".join([r.page_content for r in results])
    sources = [r.page_content for r in results]
    answer = generate_answer(request.question, context)
    return AnswerResponse(answer=answer, sources=sources)

@router.post("/reset")
async def reset():
    global db
    db = None
    return {"message": "Database reset successfully"}