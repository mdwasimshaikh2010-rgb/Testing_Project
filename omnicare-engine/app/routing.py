import os
from mistralai import Mistral

def classify_intent(user_query: str) -> str:
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        return "GENERAL"
    client = Mistral(api_key=api_key)
    prompt = f"Classify intent into strictly one word [REFUND, INVENTORY, GENERAL]: {user_query}"
    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip().upper()
