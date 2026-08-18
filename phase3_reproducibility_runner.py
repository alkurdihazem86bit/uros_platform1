from pathlib import Path
import hashlib
import json
import platform
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
MANIFEST = OUT / "run_manifest.json"

EXPECTED = {
    "output/benchmark_runner_audit.json": {
        "producer": "benchmark_runner.py",
        "consumer": "phase2_gate_runner_enforced.py",
    },
    "output/benchmark_runner_audit.csv": {
        "producer": "benchmark_runner.py",
        "consumer": "phase3_reproducibility_runner.py",
    },
    "output/phase2_gate_report.json": {
        "producer": "phase2_gate_runner_enforced.py",
        "consumer": "phase3_reproducibility_runner.py",
    },
}


def fail(message):
    print(f"FAIL {message}")
    sys.exit(1)


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest():
    if not MANIFEST.exists():
        fail("missing run_manifest.json")

    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid manifest JSON: {exc}")

    if not isinstance(manifest, dict):
        fail("manifest root must be an object")

    if manifest.get("schema_version") != "1.0":
        fail("unsupported manifest schema_version")

    if not isinstance(manifest.get("run"), dict):
        fail("missing manifest run object")

    if not isinstance(manifest.get("artifacts"), list):
        fail("missing manifest artifacts list")

    return manifest


def validate_run(manifest):
    run = manifest["run"]

    required_run_fields = [
        "run_id",
        "commit_sha",
        "timestamp_utc",
        "python",
        "platform",
        "worktree_status",
    ]

    for field in required_run_fields:
        if field not in run:
            fail(f"missing run field {field}")

    if not run["commit_sha"]:
        fail("empty commit_sha")

    if not run["timestamp_utc"]:
        fail("empty timestamp_utc")


def validate_artifacts(manifest):
    indexed = {}

    for artifact in manifest["artifacts"]:
        if not isinstance(artifact, dict):
            fail("artifact entry must be an object")

        path = artifact.get("path")
        if not path:
            fail("artifact missing path")

        if path in indexed:
            fail(f"duplicate artifact {path}")

        indexed[path] = artifact

    for expected_path, expected in EXPECTED.items():
        artifact = indexed.get(expected_path)

        if artifact is None:
            fail(f"manifest missing artifact {expected_path}")

        if artifact.get("required") is not True:
            fail(f"artifact not marked required {expected_path}")

        if artifact.get("producer") != expected["producer"]:
            fail(f"producer mismatch {expected_path}")

        if artifact.get("consumer") != expected["consumer"]:
            fail(f"consumer mismatch {expected_path}")

        file_path = ROOT / expected_path

        if not file_path.exists() or not file_path.is_file():
            fail(f"missing artifact {expected_path}")

        expected_size = artifact.get("size")
        actual_size = file_path.stat().st_size

        if expected_size != actual_size:
            fail(f"size mismatch {expected_path}")

        expected_hash = artifact.get("sha256")
        actual_hash = sha256_file(file_path)

        if expected_hash != actual_hash:
            fail(f"sha256 mismatch {expected_path}")


def main():
    manifest = load_manifest()
    validate_run(manifest)
    validate_artifacts(manifest)

    report = {
        "status": "PASS",
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "machine": platform.machine(),
            "processor": platform.processor(),
        },
        "manifest": "run_manifest.json",
        "validated_artifacts": sorted(EXPECTED),
    }

    report_path = OUT / "phase3_reproducibility_report.json"
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("PASS")


if __name__ == "__main__":
    main()
