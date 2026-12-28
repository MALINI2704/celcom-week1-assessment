# Part D — Support Ticket Classifier (Streamlit + Ollama)

## How to Install
```powershell
pip install -r requirements.txt
```
Make sure Ollama is running (`ollama serve`) with a model like `llama3.2` (`ollama pull llama3.2`).

## How to Run
```powershell
streamlit run part_d/app.py
```

## Sample Output
Input: `"I was charged twice this month, please refund."`
```json
{
  "category": "billing",
  "sentiment": "negative",
  "reply": "We apologize for the duplicate charge on your account. Our billing team is reviewing it and will process your refund shortly."
}
```

## Test Screenshots
Save screenshots of the 3 test messages in `part_d/screenshots/`:
1. `screenshots/test1_billing.png`
2. `screenshots/test2_technical.png`
3. `screenshots/test3_general.png`
