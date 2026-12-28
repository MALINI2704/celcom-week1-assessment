# Task C2 — Fix a weak prompt

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

IMPROVED_PROMPT = """You are a helpful customer support triage assistant.

Rules:
- Length: Write a summary of 1 to 2 short sentences (under 35 words).
- Tone: Polite, neutral, and clear.
- Output ONLY valid JSON with keys: "summary", "action_items" (list), and "priority" ("low", "medium", or "high").

Example:
Email: "I was charged twice for order #102. Please refund the extra charge today."
Output:
{
  "summary": "Customer was billed twice for order #102 and requests an immediate refund.",
  "action_items": ["Check billing for order #102", "Issue refund for duplicate charge"],
  "priority": "high"
}

Email:
"Our team cannot export PDF invoices since this morning. It shows an error every time. Please fix it."
Output:"""

if __name__ == "__main__":
    resp = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": OLLAMA_MODEL,
            "stream": False,
            "format": "json",
            "messages": [{"role": "user", "content": IMPROVED_PROMPT}],
        },
        timeout=180,
    )
    resp.raise_for_status()
    print(resp.json()["message"]["content"])
