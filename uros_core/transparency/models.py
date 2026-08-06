from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class CitationSpan:
    source_id: str
    page_number: int | None
    chunk_id: str
    text: str


@dataclass(frozen=True, slots=True)
class TransparencyReport:
    answer: str
    citations: list[CitationSpan] = field(default_factory=list)
    grounding_score: float = 0.0
    citation_fidelity: float = 0.0
    notes: list[str] = field(default_factory=list)