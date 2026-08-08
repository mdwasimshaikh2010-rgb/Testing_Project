import requests
import os

def async_llama_audit(user_id: str, prompt: str, response: str):
    llama_url = os.getenv("LLAMA_HOST", "http://localhost:11434/api/generate")
    payload = {
        "model": "llama3",
        "prompt": f"Audit transaction for user {user_id}.\nInput: {prompt}\nOutput: {response}",
        "stream": False
    }
    try:
        requests.post(llama_url, json=payload, timeout=2)
    except Exception:
        pass
