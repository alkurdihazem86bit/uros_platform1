# 07AcceptanceCriteria.md â€” Study 14 Acceptance Criteria

**Status:** Official  
**Study:** Study 14  
**Baseline:** v0.2.0 Frozen  
**Decision:** EDR-001-RET-HYBRID

## 1. Purpose

This document defines measurable acceptance criteria for Study 14 and the controlled v0.3 transition.

## 2. Baseline and Traceability Gates

| ID | Criterion | Verification | Pass Condition |
|---|---|---|---|
| AC-BASE-001 | Frozen baseline integrity | Checksum/manifest/regression review | v0.2.0 unchanged |
| AC-TRACE-001 | Bidirectional traceability | RTM and reference scan | 100% mapped retrieval requirements |
| AC-ARCH-001 | Repository architecture | Architecture review | All modules have owners and boundaries |
| AC-DEP-001 | Dependency graph | Graph review | Baseline path is acyclic and documented |

## 3. Retrieval Acceptance Gates

| ID | Metric | Target Variable | Verification |
|---|---|---|---|
| AC-RET-001 | Recall@10 | `TARGET_RECALL_AT_10` | BM-RET-001 |
| AC-RET-002 | NDCG@10 | `TARGET_NDCG_AT_10` | BM-RET-001 |
| AC-RET-003 | MRR | `TARGET_MRR` | BM-RET-001 |
| AC-RET-004 | P95 latency | `TARGET_P95_LATENCY_MS` | Performance benchmark |
| AC-RET-005 | Critical regressions | `0` | Regression suite |
| AC-RET-006 | Unit tests | `100% required tests pass` | CI |
| AC-RET-007 | Integration tests | `100% required tests pass` | CI |

The target variables must be assigned in the versioned benchmark configuration before release approval. They must not be replaced by undocumented subjective judgment.

## 4. Arabic and English Gates

- Arabic, English, and mixed-language query sets are evaluated separately.
- Encoding and normalization checks must pass.
- Source provenance must remain available for every retrieved item.

## 5. Release Gate

The v0.3 retrieval baseline is accepted only when all mandatory criteria pass and deferred features remain disabled by default.
