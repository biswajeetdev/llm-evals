from typing import List


def leaderboard(results: List[dict]) -> str:
    eval_names = sorted({r["eval"] for r in results})
    by_model: dict[str, dict] = {}
    latency_by_model: dict[str, list] = {}

    for r in results:
        m = r["model"]
        by_model.setdefault(m, {})
        latency_by_model.setdefault(m, [])
        by_model[m][r["eval"]] = r["accuracy"]
        latency_by_model[m].append(r["avg_latency_ms"])

    eval_headers = " | ".join(e.capitalize() for e in eval_names)
    header = f"| Model | {eval_headers} | **Avg** | Latency |"
    sep = "| --- |" + " :---: |" * (len(eval_names) + 2)

    rows = []
    for model in sorted(by_model, key=lambda m: -sum(by_model[m].values())):
        scores = [by_model[model].get(e, 0.0) for e in eval_names]
        avg = sum(scores) / len(scores) if scores else 0.0
        avg_lat = int(sum(latency_by_model[model]) / len(latency_by_model[model]))
        cells = " | ".join(f"{s:.0%}" for s in scores)
        rows.append(f"| `{model}` | {cells} | **{avg:.0%}** | {avg_lat}ms |")

    return "\n".join([header, sep] + rows)


def detail_report(result: dict) -> str:
    lines = [
        f"### {result['eval'].capitalize()} — `{result['model']}`",
        f"Accuracy: **{result['accuracy']:.0%}** over {result['n']} items | "
        f"Avg latency: {result['avg_latency_ms']}ms",
        "",
        "| # | Input | Expected | Got | Score |",
        "| --- | --- | --- | --- | :---: |",
    ]
    for i, r in enumerate(result["results"], 1):
        inp = str(r["input"])[:50].replace("|", "∣")
        exp = str(r["expected"])[:30].replace("|", "∣")
        got = str(r["answer"])[:50].replace("|", "∣")
        lines.append(f"| {i} | {inp} | {exp} | {got} | {r['score']:.0%} |")
    return "\n".join(lines)
