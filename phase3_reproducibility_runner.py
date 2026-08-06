from pathlib import Path
import json, hashlib, platform, sys

root = Path(__file__).resolve().parent
out = root / "output"
out.mkdir(exist_ok=True)

files = [
    out / "benchmark_runner_audit.json",
    out / "benchmark_runner_audit.csv",
    out / "phase2_gate_report.json",
    out / "run_summary.txt",
]

records = []
for f in files:
    if not f.exists():
        print(f"FAIL missing {f.name}")
        sys.exit(1)
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    records.append({"file": f.name, "sha256": h, "size": f.stat().st_size})

env = {
    "python": sys.version.split()[0],
    "platform": platform.platform(),
    "machine": platform.machine(),
    "processor": platform.processor(),
}

report = {
    "status": "PASS",
    "environment": env,
    "files": records,
}

(out / "phase3_reproducibility_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print("PASS")
