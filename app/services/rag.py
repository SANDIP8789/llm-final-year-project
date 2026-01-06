import requests

# 🔴 HARD-CODED API KEY (FOR DEMO / COLLEGE PROJECT)
OPENROUTER_API_KEY = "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"

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "mistralai/mistral-7b-instruct"


def generate_answer(context: str, question: str) -> str:
    if not OPENROUTER_API_KEY:
        return "API key missing."

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "LLM Document Q&A System"
    }

    prompt = f"""
Answer the question strictly using the context below.
If the answer is not present, say "Answer not found in the document".

Context:
{context}

Question:
{question}
"""

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    if response.status_code != 200:
        return f"LLM Error ({response.status_code}): {response.text}"

    return response.json()["choices"][0]["message"]["content"]
