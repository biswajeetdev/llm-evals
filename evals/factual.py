import json
from pathlib import Path

DATASET = Path(__file__).parent.parent / "datasets" / "factual.json"


def load() -> list:
    return json.loads(DATASET.read_text())


def prompt_template(item: dict) -> str:
    return (
        "Answer the question as concisely as possible — "
        "a single word, number, or short phrase only.\n\n"
        f"Q: {item['question']}\nA:"
    )


def score(answer: str, expected: str) -> float:
    a = answer.lower().strip().rstrip(".")
    e = expected.lower().strip()
    if e in a:
        return 1.0
    # partial credit: fraction of expected words present in answer
    e_words = set(e.split())
    a_words = set(a.split())
    overlap = e_words & a_words
    return len(overlap) / len(e_words) if e_words else 0.0
