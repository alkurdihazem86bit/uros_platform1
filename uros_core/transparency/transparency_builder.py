from __future__ import annotations

from uros_core.transparency.grounding_checker import GroundingChecker
from uros_core.transparency.models import CitationSpan, TransparencyReport


class TransparencyBuilder:
    def __init__(self) -> None:
        self.checker = GroundingChecker()

    def build(self, answer: str, citations: list[CitationSpan], notes: list[str] | None = None) -> TransparencyReport:
        notes = notes or []
        grounding = self.checker.score(answer, citations)
        citation_fidelity = 1.0 if citations else 0.0
        return TransparencyReport(
            answer=answer,
            citations=citations,
            grounding_score=grounding,
            citation_fidelity=citation_fidelity,
            notes=notes,
        )