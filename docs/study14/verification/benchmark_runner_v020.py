from pathlib import Path
import sys

LINE = "documents_loaded sources_count run_id threshold_status retrieval_schema_status gold_schema_status"
root = Path(__file__).resolve().parent
pm = root / "U-ROS-Specification" / "17_Project_Management"
generated = pm / "generated"

def fail(msg):
    print(msg)
    sys.exit(1)

for i in range(1, 6):
    p = generated / f"doc_{i}.md"
    if not p.exists():
        fail(f"FAIL missing {p.name}")
    if p.read_text(encoding='utf-8').strip() != LINE:
        fail(f"FAIL benchmark drift in {p.name}")

print('PASS')
