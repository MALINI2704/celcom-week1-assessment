# Task A1 — Text cleaning function


def clean_text(text: str) -> str:
    # 1. Remove leading/trailing spaces and lowercase everything
    text = text.strip().lower()

    # 2. Remove the required punctuation characters
    for ch in ".,!?;:'\"":
        text = text.replace(ch, "")

    # 3. Split on any whitespace and join with a single space
    return " ".join(text.split())


if __name__ == "__main__":
    sample = "  Hello,   World!!  Welcome to   AI.  "
    result = clean_text(sample)
    print("Result:", repr(result))
    assert result == "hello world welcome to ai"
    print("Task A1 passed!")
