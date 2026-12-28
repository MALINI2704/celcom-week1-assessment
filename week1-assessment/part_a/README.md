# Part A — Programming Basics in Python

## How to Install
From `week1-assessment/`:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Add `MY_API_KEY=demo-key-123` to `.env`.

## How to Run
```powershell
python part_a/a1_clean.py
python part_a/a2_words.py
python part_a/a3_json.py
python part_a/a4_api.py
```

## Sample Output
```text
Result: 'hello world welcome to ai'
Task A1 passed!

All counts: {'ai': 3, 'is': 3, 'fun': 1, 'and': 2, 'new': 1, 'here': 1}
Top 2: [('ai', 3), ('is', 3)]
Task A2 passed!

Valid JSON: {'Chennai': 1650, 'Bengaluru': 1100, 'Hyderabad': 900}
Error: File not found -> missing.json
Missing file: {}

Sent JSON: {'hello': 'world'}
Task A4 passed!
```

## Short Explanations (Task A4)
- **What is a virtual environment (`venv`)?** A `venv` is an isolated Python folder for one project so its installed packages don't clash with other projects or the system Python.
- **Why must `.env` be in `.gitignore`?** `.env` holds secret API keys and passwords, so `.gitignore` stops Git from accidentally uploading your secrets.
