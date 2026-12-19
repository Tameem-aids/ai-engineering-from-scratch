
import os
import requests
from openai import OpenAI

API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not API_KEY:
    raise RuntimeError("OPENROUTER_API_KEY is not set")

MODEL = "openrouter/free"

PROMPT = "Explain what an API is in two simple sentences."

BASE_URL = "https://openrouter.ai/api/v1"


def call_with_sdk():
    print("\n1. Using the SDK:")

    client = OpenAI(
        base_url=BASE_URL,
        api_key=API_KEY,
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": PROMPT}
        ],
    )

    print("SDK response:")
    print(response.choices[0].message.content)


def call_with_http():
    print("\n2. Using raw HTTP:")

    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": PROMPT}
            ],
        },
        timeout=60,
    )

    response.raise_for_status()

    result = response.json()

    print("HTTP response:")
    print(result["choices"][0]["message"]["content"])


if __name__ == "__main__":
    print("=== OpenRouter API Calls ===")
    call_with_sdk()
    call_with_http()
