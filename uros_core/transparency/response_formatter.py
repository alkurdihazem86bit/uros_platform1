from __future__ import annotations

from uros_core.transparency.models import TransparencyReport


class ResponseFormatter:
    def format(self, report: TransparencyReport) -> dict:
        return {
            "answer": report.answer,
            "grounding_score": report.grounding_score,
            "citation_fidelity": report.citation_fidelity,
            "citations": [
                {
                    "source_id": c.source_id,
                    "page_number": c.page_number,
                    "chunk_id": c.chunk_id,
                    "text": c.text,
                }
                for c in report.citations
            ],
            "notes": report.notes,
        }