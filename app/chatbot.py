import requests

from app.config import OLLAMA_URL, MODEL, REQUEST_TIMEOUT


def get_chatbot_response(user_message):
    with open("app/system_prompt.txt", "r", encoding="utf-8") as file:
        system_prompt = file.read()

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    return response.json()["message"]["content"]