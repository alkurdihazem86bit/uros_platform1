from __future__ import annotations

from dataclasses import dataclass

from uros_core.decision.config import DecisionConfig
from uros_core.decision.models import RetrievedChunk


@dataclass(slots=True)
class ContextValidationResult:
    valid: bool
    reasons: list[str]


class ContextValidator:
    def __init__(self, config: DecisionConfig | None = None) -> None:
        self.config = config or DecisionConfig()

    def validate(self, chunks: list[RetrievedChunk]) -> ContextValidationResult:
        reasons: list[str] = []
        if not chunks:
            return ContextValidationResult(valid=False, reasons=["empty evidence set"])
        if len(chunks) < self.config.min_chunks:
            reasons.append(f"evidence chunks below minimum: {len(chunks)} < {self.config.min_chunks}")
        if self.config.require_page_attribution and any(c.page_number is None for c in chunks):
            reasons.append("missing page attribution")
        if len(chunks) > self.config.max_chunks:
            reasons.append(f"too many chunks: {len(chunks)} > {self.config.max_chunks}")
        return ContextValidationResult(valid=not reasons, reasons=reasons)