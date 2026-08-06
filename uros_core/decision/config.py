from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DecisionConfig:
    min_evidence_score: float = 0.35
    min_confidence: float = 0.55
    min_chunks: int = 2
    require_page_attribution: bool = True
    max_chunks: int = 12