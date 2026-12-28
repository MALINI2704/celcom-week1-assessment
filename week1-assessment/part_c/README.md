# Part C — Prompt Engineering (Ollama)

## How to Install
```powershell
pip install -r requirements.txt
```
Make sure Ollama is running locally (`ollama serve`) and you have a model pulled (e.g. `ollama pull llama3.2`).

## How to Run
```powershell
python part_c/c1_prompts.py
python part_c/c2_fix_prompt.py
```

## Sample Output
```json
{
  "name": "Divya Raman",
  "role": "Data Analyst",
  "years_of_experience": 3,
  "skills": ["SQL", "Power BI", "Python"],
  "notice_period_days": 30
}
```
