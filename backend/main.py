# main.py
from fastapi import FastAPI
from routes.rag_routes import router
from dotenv import load_dotenv
from utils.state import stored_chunks, index

load_dotenv()

app = FastAPI(title="RAG Chatbot API")
@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(router)  