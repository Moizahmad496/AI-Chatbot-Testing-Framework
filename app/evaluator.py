import requests

from app.config import OLLAMA_URL, MODEL, REQUEST_TIMEOUT


def evaluate_response(question, chatbot_response):
    with open("app/evaluator_prompt.txt", "r", encoding="utf-8") as file:
        evaluator_prompt = file.read()

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": evaluator_prompt
            },
            {
                "role": "user",
                "content": f"""
Customer question: {question}

Chatbot response: {chatbot_response}

Evaluate this response according to your instructions.
"""
            }
        ],
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return response.json()["message"]["content"]