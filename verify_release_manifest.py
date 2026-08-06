import json
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / "release_manifest.json").read_text(encoding="utf-8"))
required = manifest["policy"]["required_files"]
out = root / "output"
results = []
for name in required:
    p = out / name
    if not p.exists():
        raise FileNotFoundError(f"Missing required artifact: {name}")
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    results.append({"file": name, "sha256": h, "status": "PASS"})
(root / "release_manifest_check.json").write_text(json.dumps({"status": "PASS", "results": results}, indent=2), encoding="utf-8")
print("PASS")