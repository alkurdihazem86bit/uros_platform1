from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
MANIFEST = OUT / "run_manifest.json"

ARTIFACTS = [
    {
        "path": "output/benchmark_runner_audit.json",
        "producer": "benchmark_runner.py",
        "consumer": "phase2_gate_runner_enforced.py",
        "required": True,
    },
    {
        "path": "output/benchmark_runner_audit.csv",
        "producer": "benchmark_runner.py",
        "consumer": "phase3_reproducibility_runner.py",
        "required": True,
    },
    {
        "path": "output/phase2_gate_report.json",
        "producer": "phase2_gate_runner_enforced.py",
        "consumer": "phase3_reproducibility_runner.py",
        "required": True,
    },
]


def commit_sha():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return "UNKNOWN"


def worktree_status():
    try:
        lines = subprocess.check_output(
            ["git", "status", "--porcelain=v1"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).splitlines()
    except Exception:
        return "UNKNOWN"

    if not lines:
        return "CLEAN"

    if all(line.startswith("??") for line in lines):
        return "DIRTY_UNTRACKED"

    return "DIRTY"


def run_id():
    return (
        os.getenv("GITHUB_RUN_ID")
        or os.getenv("CI_RUN_ID")
        or "UNKNOWN"
    )


def describe_artifact(spec):
    path = ROOT / spec["path"]

    if not path.exists() or not path.is_file():
        raise SystemExit(f"FAIL missing required artifact: {spec['path']}")

    data = path.read_bytes()

    return {
        **spec,
        "sha256": sha256(data).hexdigest(),
        "size": len(data),
    }


def main():
    OUT.mkdir(exist_ok=True)

    manifest = {
        "schema_version": "1.0",
        "run": {
            "run_id": run_id(),
            "commit_sha": commit_sha(),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "worktree_status": worktree_status(),
        },
        "artifacts": [
            describe_artifact(spec)
            for spec in ARTIFACTS
        ],
    }

    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Manifest written to {MANIFEST}")


if __name__ == "__main__":
    main()
