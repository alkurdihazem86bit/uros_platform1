from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "documents" / "extracted.json"
BENCH = ROOT / "eval" / "benchmark_dataset.jsonl"
OUT = ROOT / "eval"
OUT.mkdir(exist_ok=True)

if __name__ == "__main__":
    docs = json.loads(DOCS.read_text(encoding="utf-8")) if DOCS.exists() else []
    bench = [json.loads(x) for x in BENCH.read_text(encoding="utf-8").splitlines() if x.strip()] if BENCH.exists() else []
    rows = []
    for q in bench:
        rel = [d for d in docs if d.get("source_file") == q["relevant_file"]]
        score = 1.0 if rel else 0.0
        rows.append({"qid": q["qid"], "query": q["query"], "score": score, "hit": bool(rel), "relevant_file": q["relevant_file"]})
    (OUT / "retrieval_eval.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in rows), encoding="utf-8")
    print(f"EVAL {len(rows)}")
