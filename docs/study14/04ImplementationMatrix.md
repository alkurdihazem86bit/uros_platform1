# 04ImplementationMatrix.md â€” Study 14 Implementation Matrix

**Status:** Official  
**Study:** Study 14  
**Baseline:** v0.2.0 Frozen  
**Decision Anchor:** EDR-001-RET-HYBRID

## 1. Purpose

This matrix converts Study 14 requirements into repository, module, test, CI, and release references without modifying the frozen baseline.

## 2. Matrix

| ID | Requirement/Capability | Repository Area | Test/Gate | Version | Status |
|---|---|---|---|---|---|
| IMPL-RET-001 | Sparse retrieval contract | `src/retrieval/` | Unit + integration | v0.3 | Immediate |
| IMPL-RET-002 | Dense retrieval contract | `src/retrieval/` | Unit + integration | v0.3 | Immediate |
| IMPL-RET-003 | Hybrid fusion | `src/retrieval/` | Integration + benchmark | v0.3 | Immediate |
| IMPL-RET-004 | Basic reranking | `src/retrieval/` | Ranking + benchmark | v0.3 | Immediate |
| IMPL-RET-005 | Arabic/English retrieval validation | `tests/integration/retrieval/` | Language-separated benchmark | v0.3 | Immediate |
| IMPL-RET-006 | Provenance and trace IDs | `src/retrieval/`, `schemas/` | Traceability test | v0.3 | Immediate |
| IMPL-RET-007 | Query expansion | Retrieval enhancement boundary | Benchmark + regression | v0.4 | Deferred |
| IMPL-RET-008 | Query rewriting | Retrieval enhancement boundary | Benchmark + regression | v0.4 | Deferred |
| IMPL-RET-009 | Adaptive/domain routing | Retrieval policy boundary | Policy + benchmark | v0.5 | Deferred |
| IMPL-RET-010 | Knowledge-graph retrieval | Future reasoning boundary | Acceptance + governance | Later | Deferred |

## 3. Traceability

- Governing EDR: `EDR-001-RET-HYBRID`
- RTM: `RTM-RET-01`
- Acceptance: `AC-RET-001`
- Benchmark: `BM-RET-001`
- Architecture: `ARCH-RET-01`
- ADRs: `ADR-002` through `ADR-005`

## 4. Status Rules

- Immediate items may proceed only after Study 14 readiness gates pass.
- Deferred items remain disabled by default.
- Frozen baseline items cannot be modified through this matrix.
- Every implementation row requires test and CI ownership before promotion.

## 5. Completion Rule

The matrix is complete when every approved item has a repository location, version target, test path, CI gate, and traceability reference.
