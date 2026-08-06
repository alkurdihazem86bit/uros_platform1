from __future__ import annotations

import re

from uros_core.transparency.models import CitationSpan


class CitationValidator:
    PAGE_PATTERN = re.compile(r"(صفحة\s+\d+|\\bpage\\s+\\d+\\b)", re.IGNORECASE)

    def validate(self, answer: str, citations: list[CitationSpan]) -> tuple[bool, list[str]]:
        reasons: list[str] = []
        if not citations:
            return False, ["no citations"]
        if not any(c.page_number is not None for c in citations):
            reasons.append("missing page citations")
        if not self.PAGE_PATTERN.search(answer) and any(c.page_number is not None for c in citations):
            reasons.append("answer lacks explicit page attribution")
        return (not reasons, reasons)