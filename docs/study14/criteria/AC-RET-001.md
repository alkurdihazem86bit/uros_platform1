# AC-RET-001 — Retrieval Acceptance Criterion

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01

## 1. Purpose

This acceptance criterion defines the minimum v0.3 retrieval baseline required to satisfy Study 14 governance.

## 2. Acceptance Statement

The retrieval subsystem shall implement a minimal hybrid retrieval pipeline that combines sparse and dense retrieval signals and remains traceable to the governing EDR, RTM, benchmark suite, and repository boundary.

## 3. Measurable Checks

- Recall@10 is defined for the retrieval benchmark.
- MRR is defined for the retrieval benchmark.
- NDCG@10 is defined for the retrieval benchmark.
- P95 latency is defined for the retrieval benchmark.
- The retrieval implementation references EDR-001-RET-HYBRID.
- The repository boundary references RTM-RET-01.
- The benchmark references AC-RET-001.

## 4. Related Requirements

- REQ-RET-001
- REQ-RET-002
- REQ-RET-003
- REQ-RET-004
- REQ-RET-005

## 5. Pass Condition

This criterion passes when the minimal hybrid retrieval core is present, measurable, and traceable without violating the frozen baseline.
