from pathlib import Path
import sys, csv, json

LINE = "documents_loaded sources_count run_id threshold_status retrieval_schema_status gold_schema_status"
root = Path(__file__).resolve().parent
pm = root / "U-ROS-Specification" / "17_Project_Management"
generated = pm / "generated"
out = root / "output"
out.mkdir(exist_ok=True)

rows = []

def record(check, status, detail=""):
    rows.append({"check": check, "status": status, "detail": detail})

def fail(check, detail):
    record(check, "FAIL", detail)
    write_outputs()
    print("FAIL")
    sys.exit(1)

def ok(check, detail=""):
    record(check, "PASS", detail)

def write_outputs():
    csv_path = out / "benchmark_runner_audit.csv"
    json_path = out / "benchmark_runner_audit.json"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["check", "status", "detail"])
        w.writeheader()
        w.writerows(rows)
    json_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

def must_exist(path, label):
    if not path.exists():
        fail(label, f"missing {path}")
    ok(label, str(path))

def text_of(path):
    return path.read_text(encoding="utf-8")

def main():
    baseline_docs = [
        root / "docs" / "baseline" / "BASELINE_FREEZE.md",
        root / "docs" / "adr" / "ADR-0001-baseline-freeze.md",
        root / "docs" / "decisions" / "engineering_decision_log.md",
    ]
    for p in baseline_docs:
        must_exist(p, f"doc:{p.name}")

    freeze = text_of(baseline_docs[0])
    invariants = [
        "Python Unicode objects are valid.",
        "SearchResponse serialization is valid.",
        "Pydantic model_dump is valid.",
        "Pydantic model_dump_json is valid.",
        "FastAPI serialization is valid.",
        "Generator is available and operational.",
        "Router is available and operational.",
        "Retriever is available and operational.",
        "Streamlit rendering is valid.",
        "Do not reopen frozen layers without a documented Change Event.",
        "Do not modify main.py for the closed Unicode boundary.",
        "Do not interpret diagnostic traces as production logic.",
    ]
    for item in invariants:
        if item not in freeze:
            fail("baseline_invariants", f"missing {item}")
        ok("baseline_invariants", item)

    for i in range(1, 6):
        p = generated / f"doc_{i}.md"
        must_exist(p, f"generated:{p.name}")
        content = text_of(p).strip()
        if content != LINE:
            fail(f"generated:{p.name}", "drift expected exact line")
        ok(f"generated:{p.name}", "exact match")

    req = root / "requirements.txt"
    must_exist(req, "requirements.txt")
    seen = {}
    duplicates = []
    for line in text_of(req).splitlines():
        t = line.strip()
        if not t or t.startswith("#"):
            continue
        if t in seen:
            duplicates.append(t)
        seen[t] = seen.get(t, 0) + 1
    if duplicates:
        fail("requirements_duplicates", ", ".join(sorted(set(duplicates))))
    ok("requirements_duplicates", "none")

    readme = root / "README.md"
    must_exist(readme, "README.md")
    readme_text = text_of(readme)
    readme_terms = [
        "frozen engineering baseline",
        "Unicode boundary: PASS",
        "Serialization boundary: PASS",
        "Runtime boundary: PASS",
        "docs/baseline/BASELINE_FREEZE.md",
        "docs/adr/ADR-0001-baseline-freeze.md",
        "docs/decisions/engineering_decision_log.md",
    ]
    for item in readme_terms:
        if item not in readme_text:
            fail("readme_alignment", f"missing {item}")
        ok("readme_alignment", item)

    runner = root / "benchmark_runner.py"
    must_exist(runner, "benchmark_runner.py")
    runner_text = text_of(runner)
    for item in ["sys.exit(1)", "FAIL missing", "FAIL benchmark drift"]:
        if item not in runner_text:
            fail("runner_sanity", f"missing {item}")
    ok("runner_sanity", "basic failure paths present")

    write_outputs()
    print("PASS")

if __name__ == "__main__":
    main()
