import json
from pathlib import Path

DATASET = Path(__file__).parent.parent / "datasets" / "reasoning.json"


def load() -> list:
    return json.loads(DATASET.read_text())


def prompt_template(item: dict) -> str:
    return (
        "Solve the problem. Return only the final answer — "
        "a number, fraction, or single word. No explanation.\n\n"
        f"{item['problem']}\n\nAnswer:"
    )


def score(answer: str, expected: str) -> float:
    a = answer.lower().strip().rstrip(".")
    e = expected.lower().strip()
    return 1.0 if e in a or a == e else 0.0
