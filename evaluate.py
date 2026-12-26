from pathlib import Path
import json
from assistant_core import Assistant, sample_paths

def main():
    root = Path(__file__).parent
    bot = Assistant(sample_paths())
    cases = json.loads((root / "evaluation_cases.json").read_text())
    rows = []
    for category, question, terms, expected in cases:
        answer, passages, seconds = bot.answer(question)
        actual = [f"{p.doc}:{p.page}" for p in passages]
        declined = not passages
        correct = declined if category == "absent" else all(t.lower() in answer.lower() for t in terms)
        source_ok = declined if category == "absent" else set(expected).issubset(actual)
        rows.append(dict(category=category, question=question, correct=correct, source_ok=source_ok, seconds=seconds, declined=declined, sources=actual, answer=answer))
    (root / "evaluation_results.json").write_text(json.dumps(rows, indent=2))
    lines = ["# Assignment 4: AI Assistant Evaluation", "", "Automated keyword-based correctness and expected-source coverage; not a human judgment. Absent cases pass when the assistant declines. Times measure answer retrieval only, excluding indexing.", "", "| # | Category | Question | Correct | Source coverage | Declined | Time (ms) |", "|---|---|---|---|---|---|---:|"]
    for i,r in enumerate(rows,1):
        lines.append(f"| {i} | {r['category']} | {r['question']} | {'Pass' if r['correct'] else 'Fail'} | {'Pass' if r['source_ok'] else 'Fail'} | {'Yes' if r['declined'] else 'No'} | {r['seconds']*1000:.2f} |")
    lines += ["", f"Correctness: {sum(r['correct'] for r in rows)}/20. Source coverage: {sum(r['source_ok'] for r in rows)}/20.", f"Unsupported questions declined: {sum(r['declined'] for r in rows if r['category']=='absent')}/5.", "", "Limitations: keyword matching is not semantic correctness; source coverage checks inclusion, not whether every extra citation is relevant. The test set is small and synthetic. Inspect evaluation_results.json for answers and sources."]
    (root / "evaluation_report.md").write_text("\n".join(lines)+"\n")
    print("\n".join(lines[-5:]))

if __name__ == "__main__":
    main()
