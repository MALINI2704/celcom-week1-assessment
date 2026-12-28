# Task A2 — Word frequency and top N words

from a1_clean import clean_text


def count_words(text: str) -> dict[str, int]:
    cleaned = clean_text(text)
    counts: dict[str, int] = {}
    for word in cleaned.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(text: str, n: int) -> list[tuple[str, int]]:
    counts = count_words(text)
    # Sort by count (highest first) and take the first n items
    sorted_words = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return sorted_words[:n]


if __name__ == "__main__":
    sample = "AI is fun and AI is new and AI is here"
    print("All counts:", count_words(sample))
    top_2 = top_words(sample, 2)
    print("Top 2:", top_2)
    assert top_2 == [("ai", 3), ("is", 3)]
    print("Task A2 passed!")
