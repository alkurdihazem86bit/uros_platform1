from pathlib import Path
import json, sys

root = Path(__file__).resolve().parent
audit_file = root / "output" / "benchmark_runner_audit.json"
gate_file = root / ".ci-gates.json"
outfile = root / "output" / "phase2_gate_report.json"

cfg = json.loads(gate_file.read_text(encoding="utf-8-sig"))
audit = json.loads(audit_file.read_text(encoding="utf-8"))
rows = []

def add(name, status, detail=""):
    rows.append({"check": name, "status": status, "detail": detail})

def fail(name, detail):
    add(name, "FAIL", detail)
    outfile.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("FAIL")
    sys.exit(1)

checks = {item["check"]: item for item in audit}
required = {
    "doc:BASELINE_FREEZE.md",
    "doc:ADR-0001-baseline-freeze.md",
    "doc:engineering_decision_log.md",
    "baseline_invariants",
    "generated:doc_1.md",
    "generated:doc_2.md",
    "generated:doc_3.md",
    "generated:doc_4.md",
    "generated:doc_5.md",
    "requirements_duplicates",
    "readme_alignment",
    "runner_sanity",
}

for gate in cfg.get("gates", []):
    name = gate.get("name")
    if not name:
        fail("config", "missing gate name")
    if name == "build_gate":
        if checks.get("requirements_duplicates", {}).get("status") != "PASS":
            fail(name, "requirements validation failed")
        add(name, "ENFORCED", "requirements validated")
    elif name == "schema_gate":
        if checks.get("baseline_invariants", {}).get("status") != "PASS":
            fail(name, "baseline invariants failed")
        add(name, "ENFORCED", "baseline invariants validated")
    elif name == "docs_gate":
        ok = all(checks.get(k, {}).get("status") == "PASS" for k in ["doc:BASELINE_FREEZE.md", "doc:ADR-0001-baseline-freeze.md", "doc:engineering_decision_log.md"])
        if not ok:
            fail(name, "docs validation failed")
        add(name, "ENFORCED", "docs validated")
    elif name == "benchmark_gate":
        ok = all(checks.get(k, {}).get("status") == "PASS" for k in ["generated:doc_1.md", "generated:doc_2.md", "generated:doc_3.md", "generated:doc_4.md", "generated:doc_5.md"])
        if not ok:
            fail(name, "benchmark outputs drift")
        add(name, "ENFORCED", "benchmark outputs validated")
    elif name == "regression_gate":
        if checks.get("runner_sanity", {}).get("status") != "PASS":
            fail(name, "runner sanity failed")
        add(name, "ENFORCED", "runner sanity validated")
    elif name == "reproducibility_gate":
        if any(req not in checks for req in required):
            fail(name, "missing required audit coverage")
        add(name, "ENFORCED", "audit coverage complete")
    else:
        fail(name, "unknown gate")

outfile.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
print("PASS")
