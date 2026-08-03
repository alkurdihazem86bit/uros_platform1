from pathlib import Path
import json
import sys

LINE = "documents_loaded sources_count run_id threshold_status retrieval_schema_status gold_schema_status"
root = Path(__file__).resolve().parent
pm = root / "U-ROS-Specification" / "17_Project_Management"
json_path = pm / "localretrieval.json"
generated = pm / "generated"

def fail(msg):
    print(msg)
    sys.exit(1)

if not json_path.exists():
    fail("FAIL missing localretrieval.json")

try:
    data = json.loads(json_path.read_text(encoding='utf-8-sig'))
except Exception as e:
    fail(f"FAIL invalid JSON: {e}")

items = data.get('items', [])
if len(items) != 5:
    fail("FAIL expected 5 items")

for i in range(1, 6):
    p = generated / f"doc_{i}.md"
    if not p.exists():
        fail(f"FAIL missing {p.name}")

for idx, item in enumerate(items, start=1):
    content = item.get('content', '').strip()
    if content != LINE:
        fail(f"FAIL drift in item {idx}")
    p = generated / f"doc_{idx}.md"
    if p.read_text(encoding='utf-8').strip() != LINE:
        fail(f"FAIL drift in {p.name}")

print('PASS')
