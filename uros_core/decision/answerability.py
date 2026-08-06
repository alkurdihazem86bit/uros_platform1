from __future__ import annotations

from dataclasses import dataclass

from uros_core.decision.config import DecisionConfig
from uros_core.decision.context_validator import ContextValidator
from uros_core.decision.evidence_scorer import EvidenceScorer
from uros_core.decision.exceptions import InsufficientEvidenceError, InvalidRetrievalStateError
from uros_core.decision.models import EvidenceAssessment, RetrievedChunk


@dataclass
class AnswerabilityEngine:
    config: DecisionConfig = DecisionConfig()

    def __post_init__(self) -> None:
        self.scorer = EvidenceScorer()
        self.validator = ContextValidator(self.config)

    def assess(self, question: str, chunks: list[RetrievedChunk]) -> EvidenceAssessment:
        validation = self.validator.validate(chunks)
        if not validation.valid:
            return EvidenceAssessment(
                answerable=False,
                confidence=0.0,
                evidence_score=0.0,
                required_evidence_count=self.config.min_chunks,
                matched_evidence_count=len(chunks),
                reasons=validation.reasons,
            )

        evidence_score, matched, reasons = self.scorer.score(question, chunks)
        confidence = self._confidence(evidence_score, matched)
        answerable = evidence_score >= self.config.min_evidence_score and confidence >= self.config.min_confidence
        if not answerable:
            reasons.append("evidence below threshold")

        return EvidenceAssessment(
            answerable=answerable,
            confidence=confidence,
            evidence_score=evidence_score,
            required_evidence_count=self.config.min_chunks,
            matched_evidence_count=matched,
            reasons=reasons,
        )

    def decide_or_raise(self, question: str, chunks: list[RetrievedChunk]) -> EvidenceAssessment:
        assessment = self.assess(question, chunks)
        if not chunks:
            raise InvalidRetrievalStateError("retrieval returned no chunks")
        if not assessment.answerable:
            raise InsufficientEvidenceError("; ".join(assessment.reasons) or "insufficient evidence")
        return assessment

    def _confidence(self, evidence_score: float, matched: int) -> float:
        chunk_bonus = min(matched / max(self.config.min_chunks, 1), 1.0) * 0.35
        return min((evidence_score * 0.65) + chunk_bonus, 1.0)