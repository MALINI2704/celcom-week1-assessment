# Task A3 — Reading JSON data safely

import json
from pathlib import Path


def spend_by_city(path: str | Path) -> dict[str, int | float]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            customers = json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found -> {path}")
        return {}
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in -> {path}")
        return {}

    totals: dict[str, int | float] = {}
    for customer in customers:
        city = customer["city"]
        totals[city] = totals.get(city, 0) + customer["spend"]

    # Sort cities from highest spend to lowest
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


if __name__ == "__main__":
    data_path = Path(__file__).parent / "customers.json"
    print("Valid JSON:", spend_by_city(data_path))
    print("Missing file:", spend_by_city("missing.json"))
