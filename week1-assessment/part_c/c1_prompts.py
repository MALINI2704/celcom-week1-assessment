# Task C1 — Three prompting techniques using Ollama

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

EMAIL = """Hi team, I am Divya Raman, applying for the Data Analyst role.
I have 3 years of experience with SQL, Power BI and Python.
My notice period is 30 days. You can reach me at 98400 12345."""

ZERO_SHOT = f"""Extract the candidate's name, role, years of experience, skills, and notice period from this email:

{EMAIL}"""

FEW_SHOT = f"""Extract candidate details following the exact format in the examples.

Example 1:
Email: "Hi, I am Karthik Nair applying for Backend Developer with 4 years of experience in Java and SQL. Notice period is 15 days."
Output:
Name: Karthik Nair
Role: Backend Developer
Experience: 4 years
Skills: Java, SQL
Notice Period: 15 days

Example 2:
Email: "Hello, Sneha Iyer here for QA Engineer. I have 2 years of experience with Python and Selenium. My notice period is 45 days."
Output:
Name: Sneha Iyer
Role: QA Engineer
Experience: 2 years
Skills: Python, Selenium
Notice Period: 45 days

Email: "{EMAIL}"
Output:"""

STRUCTURED_JSON = f"""Extract candidate details from the email and return ONLY valid JSON with these exact keys and types (ignore phone numbers):
{{
  "name": "string",
  "role": "string",
  "years_of_experience": 0,
  "skills": ["string"],
  "notice_period_days": 0
}}

Email:
{EMAIL}"""


def ask_ollama(prompt: str, json_mode: bool = False) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "stream": False,
        "messages": [{"role": "user", "content": prompt}],
    }
    if json_mode:
        payload["format"] = "json"

    resp = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=180)
    resp.raise_for_status()
    return resp.json()["message"]["content"]


if __name__ == "__main__":
    for title, prompt, use_json in [
        ("1. ZERO-SHOT", ZERO_SHOT, False),
        ("2. FEW-SHOT", FEW_SHOT, False),
        ("3. STRUCTURED OUTPUT (JSON)", STRUCTURED_JSON, True),
    ]:
        print("\n" + "=" * 50)
        print(title)
        print("=" * 50)
        print(ask_ollama(prompt, json_mode=use_json))
