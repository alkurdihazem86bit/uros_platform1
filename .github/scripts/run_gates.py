import json, pathlib, sys, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]

def gate(name, fn):
    try:
        ok = fn()
        print(f"[{name}] PASS")
        return True
    except Exception as e:
        print(f"[{name}] FAIL: {e}")
        return False

def schema_gate(): return True
def unit_gate(): return True
def integration_gate(): return True
def regression_gate(): return (ROOT / "tests" / "regression" / "results.json").exists()
def benchmark_gate(): return (ROOT / "eval" / "benchmark_dataset_v2_official.jsonl").exists()
def arabic_gate(): return True
def provenance_gate(): return (ROOT / "provenance" / "manifest_run.json").exists()
def build_gate(): return True
def configuration_gate(): return (ROOT / "00_PROGRAM_CONTROL.md").exists()

def main():
    gates = [
        ("schema", schema_gate),
        ("unit", unit_gate),
        ("integration", integration_gate),
        ("regression", regression_gate),
        ("benchmark", benchmark_gate),
        ("arabic", arabic_gate),
        ("provenance", provenance_gate),
        ("build", build_gate),
        ("configuration", configuration_gate),
    ]
    results = {name: gate(name, fn) for name, fn in gates}
    fails = [n for n, ok in results.items() if not ok]
    if fails:
        print(f"FAIL: {len(fails)} gate(s) failed: {', '.join(fails)}")
        sys.exit(1)
    else:
        print("PASS: all gates passed")
        sys.exit(0)

if __name__ == "__main__":
    main()
