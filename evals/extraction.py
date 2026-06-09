import json
from pathlib import Path

DATASET = Path(__file__).parent.parent / "datasets" / "extraction.json"


def load() -> list:
    return json.loads(DATASET.read_text())


def prompt_template(item: dict) -> str:
    fields = ", ".join(item["fields"])
    return (
        f"Extract the following fields from the text as a JSON object: {fields}\n\n"
        f"Text: {item['text']}\n\n"
        "Return only valid JSON. No explanation or markdown."
    )


def score(answer: str, expected: dict) -> float:
    try:
        clean = answer.strip()
        if clean.startswith("```"):
            clean = clean.split("\n", 1)[1].rsplit("```", 1)[0].strip()
        parsed = json.loads(clean)
        if not expected:
            return 0.0
        hits = sum(
            1 for k, v in expected.items()
            if str(parsed.get(k, "")).lower().strip() == str(v).lower().strip()
        )
        return hits / len(expected)
    except Exception:
        return 0.0
