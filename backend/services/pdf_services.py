import fitz
import faiss
import numpy as np
from services.embedding_services import model
from utils.state import stored_chunks, index

def clean_text(text):
    return " ".join(text.split())


def chunk_text(text, chunk_size=300):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(clean_text(chunk))

    return chunks


def process_pdf(file_bytes):

    doc = fitz.open(stream=file_bytes, filetype="pdf")

    text = ""
    for page in doc:
        text += page.get_text()

    text = clean_text(text)
    chunks = chunk_text(text)

    embeddings = model.encode(chunks)
    embeddings = np.array(embeddings).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return {
        "chunks": chunks,
        "index": index
    }