from __future__ import annotations

from collections.abc import Iterable

from uros_core.transparency.models import CitationSpan


class GroundingChecker:
    def score(self, answer: str, citations: Iterable[CitationSpan]) -> float:
        citation_list = list(citations)
        citation_text = " ".join(c.text for c in citation_list).lower()
        answer_text = answer.lower()
        tokens = [t for t in answer_text.split() if len(t) > 2]
        if not tokens:
            return 0.0
        hits = sum(1 for t in tokens if t in citation_text)
        return min(hits / len(tokens), 1.0)