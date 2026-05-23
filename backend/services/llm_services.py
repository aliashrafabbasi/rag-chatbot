import os
from groq import Groq
from dotenv import load_dotenv
from utils.state import stored_chunks, index


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def ask_llm(question, context):

    prompt = f"""
You are a helpful AI assistant.

RULES:
- Use ONLY context
- If answer not found say "Not in document"
- Be concise

Context:
{context}

Question:
{question}

Answer:
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return completion.choices[0].message.content