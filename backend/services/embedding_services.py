from sentence_transformers import SentenceTransformer
import numpy as np
from services.llm_services import ask_llm
from utils.state import stored_chunks, index

model = SentenceTransformer("all-MiniLM-L6-v2")


def ask_question_service(question, index, chunks):

    q_emb = model.encode([question])
    q_emb = np.array(q_emb).astype("float32")

    distances, indices = index.search(q_emb, k=5)

    results = [
        chunks[i]
        for i in indices[0]
        if i < len(chunks) and len(chunks[i]) > 30
    ]

    context = "\n\n".join(results)

    answer = ask_llm(question, context)

    return {
        "question": question,
        "retrieved_chunks": results,
        "answer": answer
    }