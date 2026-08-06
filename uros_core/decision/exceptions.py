from __future__ import annotations


class DecisionError(RuntimeError):
    pass


class InsufficientEvidenceError(DecisionError):
    pass


class InvalidRetrievalStateError(DecisionError):
    pass