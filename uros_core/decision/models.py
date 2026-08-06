from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class RetrievedChunk:
    chunk_id: str
    text: str
    score: float = 0.0
    page_number: int | None = None
    source_id: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class EvidenceAssessment:
    answerable: bool
    confidence: float
    evidence_score: float
    required_evidence_count: int
    matched_evidence_count: int
    reasons: list[str] = field(default_factory=list)