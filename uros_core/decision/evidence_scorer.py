from __future__ import annotations

import re
from collections.abc import Iterable

from uros_core.decision.models import RetrievedChunk


KEYWORDS = (
    "هدف",
    "أهمية",
    "منهج",
    "نتائج",
    "استنتاج",
    "مشكلة",
    "إطار",
    "دراسة",
    "بحث",
    "أثر",
    "relation",
    "method",
    "result",
    "conclusion",
    "significance",
)


class EvidenceScorer:
    def score(self, question: str, chunks: Iterable[RetrievedChunk]) -> tuple[float, int, list[str]]:
        chunk_list = list(chunks)
        q = self._normalize(question)
        q_terms = [t for t in q.split() if len(t) > 2]
        matched = 0
        score_acc = 0.0
        reasons: list[str] = []

        for chunk in chunk_list:
            text = self._normalize(chunk.text)
            overlap = sum(1 for t in q_terms if t in text)
            kw_overlap = sum(1 for k in KEYWORDS if k in text and k in q)
            local = (overlap * 0.15) + (kw_overlap * 0.2)
            if chunk.page_number is not None:
                local += 0.05
            if local > 0:
                matched += 1
            score_acc += min(local, 1.0)

        if matched == 0:
            reasons.append("no lexical or keyword overlap")
        if any(k in q for k in ("ما هي أهمية", "أهداف", "الهدف", "significance", "objective")):
            reasons.append("objective/significance query detected")

        evidence_score = min(score_acc / max(len(chunk_list), 1), 1.0)
        return evidence_score, matched, reasons

    def _normalize(self, text: str) -> str:
        text = text.lower()
        text = re.sub(r"[^\w\s\u0600-\u06FF]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text