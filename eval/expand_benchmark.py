from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "eval"
OUT.mkdir(exist_ok=True)

BASE = [
    {"qid": "q1", "query": "ما هي أهداف البحث؟", "relevant_file": "مقدمة عامة.docx"},
    {"qid": "q2", "query": "ما منهجية الدراسة؟", "relevant_file": "الفصل الأول.docx"},
    {"qid": "q3", "query": "كيف عولجت المراجع؟", "relevant_file": "الملاحق والملخص.docx"},
    {"qid": "q4", "query": "ما دور الجداول؟", "relevant_file": "الغلاف والجداول نهائي.docx"},
    {"qid": "q5", "query": "ما نطاق الفهرسة؟", "relevant_file": "الفصل الثامن.docx"},
]
EXTRA = [
    {"qid": "q6", "query": "كيف صيغت الإشكالية؟", "relevant_file": "مقدمة عامة.docx"},
    {"qid": "q7", "query": "أين وردت المنهجية التحليلية؟", "relevant_file": "الفصل الثاني.docx"},
    {"qid": "q8", "query": "ما أقسام النتائج؟", "relevant_file": "الفصل الخامس.docx"},
    {"qid": "q9", "query": "ما الحواشي أو الملاحق؟", "relevant_file": "الملاحق والملخص.docx"},
    {"qid": "q10", "query": "أين تظهر الجداول الرئيسة؟", "relevant_file": "الغلاف والجداول نهائي.docx"},
]

if __name__ == "__main__":
    data = BASE + EXTRA
    (OUT / "benchmark_dataset.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in data), encoding="utf-8")
    print(f"BENCHMARK {len(data)}")
