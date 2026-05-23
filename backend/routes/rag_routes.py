from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from utils.state import stored_chunks, index
from services.pdf_services import process_pdf
from services.embedding_services import ask_question_service

router = APIRouter()

stored_chunks = []
index = None


class QuestionRequest(BaseModel):
    question: str


@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global stored_chunks, index

    contents = await file.read()

    result = process_pdf(contents)

    stored_chunks = result["chunks"]
    index = result["index"]

    return {
        "message": "PDF uploaded",
        "chunks": len(stored_chunks)
    }


@router.post("/ask")
async def ask_question(data: QuestionRequest):
    global stored_chunks, index

    if index is None:
        return {"error": "Upload PDF first"}

    return ask_question_service(
        question=data.question,
        index=index,
        chunks=stored_chunks
    )