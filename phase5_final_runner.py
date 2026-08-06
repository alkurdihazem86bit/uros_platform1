from pathlib import Path
import json, sys

root = Path(__file__).resolve().parent
out = root / "output"
out.mkdir(exist_ok=True)

facts = [
    "Phase 1 runner PASS and audited",
    "Phase 2 gates ENFORCED",
    "Phase 3 reproducibility PASS",
    "Phase 4 governance scaffold PASS",
]

findings = [
    "baseline is stable within the validated scope",
    "gates are operational but limited to current audit coverage",
    "reproducibility evidence is file- and environment-based",
    "governance scaffold exists but remains a scaffold",
]

risks = [
    "future drift if audit coverage is not expanded",
    "timestamp warning should be eliminated in governance runner",
    "no CI system is yet bound to the local gates",
]

open_issues = [
    "CI/CD integration target not yet selected",
    "signed archive or checksum policy not yet formalized",
    "release promotion policy not yet encoded as workflow",
]

recommendations = [
    "convert local gates to CI workflow",
    "add timezone-aware UTC timestamp in governance runner",
    "define immutable release artifact policy",
]

priority = {
    "Critical": ["CI/CD integration", "immutable artifact policy"],
    "High": ["timezone-aware timestamp", "release workflow encoding"],
    "Medium": ["expanded reproducibility coverage"],
    "Low": ["documentation polishing"],
}

report = {
    "facts": facts,
    "findings": findings,
    "risks": risks,
    "open_issues": open_issues,
    "recommendations": recommendations,
    "priority_matrix": priority,
    "final_decision": "CONDITIONAL GO",
    "decision_rationale": "validated baseline is stable and governed, but CI/CD binding and immutable release policy are still open",
}

(out / "phase5_final_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print("PASS")
