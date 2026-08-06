# RET-CHG-002 Contract Test Specification

## Required Canonical Candidate Fields

Each normalized candidate must expose:

- text
- metadata
- distance
- score
- rerank_score
- source

## Required Response Fields

Each normalized response must expose:

- candidates
- timings
- fallback_used
- source

## Test Cases

1. Normalize a candidate with text and metadata.
2. Preserve raw distance.
3. Preserve a separately derived score.
4. Preserve rerank_score when available.
5. Preserve empty metadata as an empty dictionary.
6. Return a valid empty candidate list.
7. Mark fallback_used when filtered retrieval falls back.
8. Identify canonical source.
9. Identify legacy source.
10. Reject ambiguous distance/score conversion.
11. Preserve candidate ordering.
12. Preserve Arabic Unicode text.

## Non-goals

- No Chroma access.
- No BM25 execution.
- No model loading.
- No network access.
- No changes to uros_core.
- No changes to benchmark_runner.py.

## Acceptance

- Tests are deterministic.
- Tests use fake retrieval responses.
- Adapter implementation is added only after the contract tests are reviewed.
