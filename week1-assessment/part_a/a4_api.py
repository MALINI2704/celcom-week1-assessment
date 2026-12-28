# Task A4 — Calling a web API safely with retries

import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

# Load variables from week1-assessment/.env
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def post_json(url: str, payload: dict) -> dict:
    api_key = os.getenv("MY_API_KEY", "").strip()
    if not api_key:
        raise ValueError("MY_API_KEY is missing! Add it to your .env file.")

    headers = {"Authorization": f"Bearer {api_key}"}

    for attempt in range(1, 4):
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as err:
            print(f"Attempt {attempt}/3 failed: {err}")
            if attempt < 3:
                time.sleep(2)
            else:
                raise


if __name__ == "__main__":
    result = post_json("https://httpbin.org/post", {"hello": "world"})
    print("Sent JSON:", result.get("json"))
    print("Task A4 passed!")
