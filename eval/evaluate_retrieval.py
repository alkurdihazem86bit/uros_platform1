from pathlib import Path
import json
import math
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "eval" / "benchmark_dataset.jsonl"
RUN = ROOT / "retrieval" / "reranked.json"
OUT = ROOT / "eval"
OUT.mkdir(exist_ok=True)
TOP_KS = [1, 3, 5, 10]

def load_jsonl_or_json(path):
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        return []
    try:
        data = json.loads(text)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            return [data]
    except Exception:
        pass
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except Exception:
            continue
    return rows

def dcg(rels):
    return sum((2**r - 1) / math.log2(i + 2) for i, r in enumerate(rels))

def evaluate(qrels, runs):
    rows = []
    for qid, gold in qrels.items():
        preds = runs.get(qid, [])
        pred_files = [p.get("metadata", {}).get("source_file", "") for p in preds]
        rels = [1 if pf in gold else 0 for pf in pred_files]
        first_rank = next((i + 1 for i, pf in enumerate(pred_files) if pf in gold), None)
        row = {"qid": qid}
        for k in TOP_KS:
            topk = pred_files[:k]
            hit = any(pf in gold for pf in topk)
            row[f"recall@{k}"] = 1.0 if hit and gold else 0.0
            row[f"precision@{k}"] = (sum(1 for pf in topk if pf in gold) / k) if k else 0.0
            denom = dcg(sorted(rels[:k], reverse=True))
            row[f"ndcg@{k}"] = (dcg(rels[:k]) / denom) if denom > 0 else 0.0
        row["mrr"] = (1.0 / first_rank) if first_rank else 0.0
        rows.append(row)

    agg = {"queries": len(rows)}
    for k in TOP_KS:
        agg[f"recall@{k}"] = sum(r[f"recall@{k}"] for r in rows) / len(rows) if rows else 0.0
        agg[f"precision@{k}"] = sum(r[f"precision@{k}"] for r in rows) / len(rows) if rows else 0.0
        agg[f"ndcg@{k}"] = sum(r[f"ndcg@{k}"] for r in rows) / len(rows) if rows else 0.0
    agg["mrr"] = sum(r["mrr"] for r in rows) / len(rows) if rows else 0.0
    return rows, agg

if __name__ == "__main__":
    bench = load_jsonl_or_json(BENCH)
    runs = load_jsonl_or_json(RUN)

    qrels = defaultdict(set)
    run_map = defaultdict(list)

    for item in bench:
        qid = str(item.get("qid", ""))
        rel = item.get("relevant_file")
        if qid and rel:
            qrels[qid].add(rel)

    for item in runs:
        qid = str(item.get("qid", ""))
        if qid:
            run_map[qid].append(item)

    rows, agg = evaluate(qrels, run_map)

    (OUT / "retrieval_metrics.json").write_text(
        json.dumps(agg, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    (OUT / "retrieval_metrics_per_query.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in rows),
        encoding="utf-8"
    )

    print(json.dumps(agg, ensure_ascii=False, indent=2))