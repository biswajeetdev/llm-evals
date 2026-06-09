import time
import importlib
from typing import List

from .models import call

EVAL_MODULES = {
    "factual":    "evals.factual",
    "reasoning":  "evals.reasoning",
    "extraction": "evals.extraction",
}


def run_eval(eval_name: str, model: str, limit: int = None) -> dict:
    if eval_name not in EVAL_MODULES:
        raise ValueError(f"Unknown eval: {eval_name}. Available: {list(EVAL_MODULES)}")

    mod = importlib.import_module(EVAL_MODULES[eval_name])
    items = mod.load()
    if limit:
        items = items[:limit]

    results = []
    for item in items:
        prompt = mod.prompt_template(item)
        start = time.monotonic()
        try:
            answer = call(model, prompt)
        except Exception as e:
            answer = f"[ERROR: {e}]"
        latency_ms = int((time.monotonic() - start) * 1000)

        expected = item["expected"]
        score = mod.score(answer, expected)

        results.append({
            "input": _truncate(item.get("question") or item.get("problem") or item.get("text", ""), 80),
            "expected": expected,
            "answer": _truncate(answer, 120),
            "score": round(score, 3),
            "latency_ms": latency_ms,
        })

    accuracy = sum(r["score"] for r in results) / len(results) if results else 0.0
    avg_latency = sum(r["latency_ms"] for r in results) // len(results) if results else 0

    return {
        "eval": eval_name,
        "model": model,
        "n": len(results),
        "accuracy": round(accuracy, 3),
        "avg_latency_ms": avg_latency,
        "results": results,
    }


def run_suite(models: List[str], evals: List[str], limit: int = None) -> List[dict]:
    out = []
    for model in models:
        for ev in evals:
            print(f"  Running {ev} on {model}...", flush=True)
            out.append(run_eval(ev, model, limit))
    return out


def _truncate(s: str, n: int) -> str:
    s = str(s)
    return s if len(s) <= n else s[:n - 1] + "…"
