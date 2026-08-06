# uros_core/verification.py
import re
from typing import List, Dict, Any, Tuple

def compute_citation_coverage(
    report_text: str,
    evidence_used: List[Dict[str, Any]]
) -> Tuple[float, Dict[str, Any]]:
    """
    Agent C: Citation Verifier
    يحسب نسبة تغطية الاستشهادات داخل التقرير النهائي.
    """
    if not report_text or not evidence_used:
        diagnostics = {
            "total_sentences": 0,
            "sentences_with_citation": 0,
            "unknown_citation_markers": [],
            "note": "تقرير فارغ أو لا توجد أدلة مستخدمة."
        }
        return 0.0, diagnostics

    # 1. تقسيم التقرير إلى جمل
    sentences = re.split(r"[\.!\؟]+", report_text)
    sentences = [s.strip() for s in sentences if s.strip()]
    total_sentences = len(sentences)

    # 2. البحث عن أنماط الاستشهاد داخل الجمل (مثل: [1]، [المصدر، 2022])
    citation_pattern = re.compile(r"\[[^\]]+\]")
    sentences_with_citation = 0
    unknown_citation_markers = set()

    # 3. حصر المصادر المعروفة
    known_sources = set()
    for idx, ev in enumerate(evidence_used, start=1):
        known_sources.add(str(idx))

    # 4. التقييم والمطابقة
    for sent in sentences:
        matches = citation_pattern.findall(sent)
        if matches:
            sentences_with_citation += 1
            for m in matches:
                nums = re.findall(r"\d+", m)
                for n in nums:
                    if n not in known_sources:
                        unknown_citation_markers.add(m)

    coverage = sentences_with_citation / total_sentences if total_sentences > 0 else 0.0

    diagnostics = {
        "total_sentences": total_sentences,
        "sentences_with_citation": sentences_with_citation,
        "coverage_ratio": round(coverage, 3),
        "unknown_citation_markers": list(unknown_citation_markers),
    }

    return float(coverage), diagnostics