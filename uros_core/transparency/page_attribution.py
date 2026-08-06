from __future__ import annotations

from uros_core.decision.models import RetrievedChunk
from uros_core.transparency.models import CitationSpan


class PageAttribution:
    def build(self, chunks: list[RetrievedChunk]) -> list[CitationSpan]:
        spans: list[CitationSpan] = []
        for chunk in chunks:
            spans.append(
                CitationSpan(
                    source_id=chunk.source_id or "unknown",
                    page_number=chunk.page_number,
                    chunk_id=chunk.chunk_id,
                    text=chunk.text,
                )
            )
        return spans