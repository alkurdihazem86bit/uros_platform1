from __future__ import annotations

from typing import Any, Sequence


class RetrievalBridge:
    """Normalize retrieval results without changing existing retrievers."""

    def normalize_response(
        self,
        texts: Sequence[str] | None,
        metadatas: Sequence[dict[str, Any] | None] | None,
        distances: Sequence[float] | None,
        *,
        scores: Sequence[float] | None = None,
        rerank_scores: Sequence[float] | None = None,
        source: str = "canonical",
        fallback_used: bool = False,
    ) -> dict[str, Any]:
        texts = list(texts or [])
        metadatas = list(metadatas or [])
        distances = list(distances or [])
        scores = list(scores or [])
        rerank_scores = list(rerank_scores or [])

        candidates = []

        for index, text in enumerate(texts):
            metadata = (
                metadatas[index]
                if index < len(metadatas) and metadatas[index] is not None
                else {}
            )

            candidate = {
                "text": text,
                "metadata": metadata,
                "distance": (
                    distances[index]
                    if index < len(distances)
                    else None
                ),
                "score": (
                    scores[index]
                    if index < len(scores)
                    else None
                ),
                "rerank_score": (
                    rerank_scores[index]
                    if index < len(rerank_scores)
                    else None
                ),
                "source": source,
            }

            candidates.append(candidate)

        return {
            "candidates": candidates,
            "source": source,
            "fallback_used": bool(fallback_used),
        }
