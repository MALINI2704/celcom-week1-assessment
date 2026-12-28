# Week 1 Assessment — Programming Basics & LLM Engineering

A hands-on repository covering **Python fundamentals**, **prompt engineering techniques**, and a **Streamlit Support Ticket Classifier** powered locally by **Ollama**.

---

## Repository Structure

```text
celcom-week1-assessment/
├── README.md
├── requirements.txt
├── part_a/
│   ├── README.md
│   ├── a1_clean.py          # Text cleaning function
│   ├── a2_words.py          # Word frequency & top-N words
│   ├── customers.json       # Sample customer spend dataset
│   ├── a3_json.py           # Safe JSON reading & city spend aggregation
│   └── a4_api.py            # HTTP POST with Bearer auth, timeout & retries
├── part_c/
│   ├── README.md
│   ├── c1_prompts.py        # Zero-shot, Few-shot, and Structured JSON prompts
│   └── c2_fix_prompt.py     # Improved support-email triage prompt
└── part_d/
    ├── README.md
    ├── app.py               # Streamlit Support Ticket Classifier UI
    ├── test1_billing.png
    ├── test2_technical.png
    └── test3_general.png
```

---

## Tech Stack

- **Language:** Python 3.10+
- **Libraries:** `requests`, `python-dotenv`, `streamlit`
- **LLM:** Ollama (`qwen2.5-coder:3b`, local — no external LLM API key required)

---

## Setup Instructions

1. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Create a `.env` file (excluded from Git via `.gitignore`):
   ```env
   MY_API_KEY=demo-key-123
   OLLAMA_URL=http://localhost:11434
   OLLAMA_MODEL=qwen2.5-coder:3b
   ```

> **Why `venv` & `.gitignore`?**
> - A **virtual environment (`venv`)** isolates a project's Python interpreter and packages so dependencies never conflict across projects.
> - **`.env` must be in `.gitignore`** because it stores sensitive API keys and credentials that should never be committed or exposed on GitHub.

---

## Part A — Programming Basics in Python

```powershell
python part_a/a1_clean.py
python part_a/a2_words.py
python part_a/a3_json.py
python part_a/a4_api.py
```

| Task | What It Does | Verified Output |
|---|---|---|
| **A1** | `clean_text(text)` trims spaces, lowercases, strips punctuation, collapses spaces | `'hello world welcome to ai'` |
| **A2** | `count_words(text)` & `top_words(text, 2)` | `[('ai', 3), ('is', 3)]` |
| **A3** | `spend_by_city(path)` aggregates & sorts spend; handles missing/invalid JSON safely | `{'Chennai': 1650, 'Bengaluru': 1100, 'Hyderabad': 900}` |
| **A4** | `post_json(url, payload)` sends Bearer auth, 30s timeout, 3 retries (2s delay) to `httpbin.org/post` | `Sent JSON: {'hello': 'world'}` |

---

## Part C — Prompt Engineering (Ollama)

```powershell
python part_c/c1_prompts.py
python part_c/c2_fix_prompt.py
```

- **Task C1:** Compares **Zero-shot**, **Few-shot** (2 examples), and **Structured JSON** prompts to extract `name`, `role`, `years_of_experience`, `skills`, and `notice_period_days` from a candidate email. Structured JSON was most reliable due to fixed keys and types.
- **Task C2:** Upgrades `"Summarise this email."` by adding a role, length/tone rules, a fixed JSON schema (`summary`, `action_items`, `priority`), and one example.

---

## Part D — Support Ticket Classifier (Streamlit)

```powershell
streamlit run part_d/app.py
```

- Classifies customer messages into **category** (`billing`, `technical`, `general`), **sentiment** (`positive`, `neutral`, `negative`), and a polite **reply** (max 2 sentences).
- Handles network/Ollama errors and invalid JSON gracefully without crashing.
- Includes 1-click test buttons and screenshots for all 3 required test cases in [`part_d/`](./part_d/):
  1. `"I was charged twice this month, please refund."` → `billing`, `negative`
  2. `"The app crashes every time I upload a photo."` → `technical`, `negative`
  3. `"Do you have an office in Chennai?"` → `general`, `neutral`
