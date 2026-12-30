def is_valid_api_key(key: str)->bool:
    return key.startswith("sk-") and len(key) > 10


import requests

def fetch_summary(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Input text cannot be empty")

    response = requests.post(
        "https://api.example-llm.com/summarize",
        json={"text": text},
        timeout=5,
    )
    response.raise_for_status()
    return response.json()["summary"]
