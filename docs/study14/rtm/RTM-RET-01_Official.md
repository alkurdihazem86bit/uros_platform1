# RTM-RET-01 — Retrieval Traceability Matrix

**Status:** Official  
**Scope:** Study 14 — Retrieval architecture decision support for U-ROS v0.3  
**Primary Decision Record:** EDR-001-RET-HYBRID  
**Governance Role:** Traceability hub for retrieval-related requirements, acceptance criteria, benchmarks, and architecture references

## 1. Purpose

RTM-RET-01 is the canonical traceability matrix for the retrieval architecture decision set in Study 14. It provides bidirectional mapping between requirements, acceptance criteria, validation artifacts, architecture references, and the governing EDR. It is intentionally lightweight and does not duplicate decision logic from EDR-001.

## 2. Traceability Principles

1. Every retrieval requirement must trace to exactly one governing decision record.
2. Every acceptance criterion must trace to one or more requirements.
3. Every benchmark must trace to the acceptance criteria it evaluates.
4. Every architecture reference must trace to the requirements it constrains.
5. Every implementation artifact must expose the identifiers needed to reconstruct the trace.
6. The RTM is the source of truth for trace links, but not for decision rationale.

## 3. Canonical Identifiers

| Artifact Type | Canonical ID | Description |
|---|---|---|
| Decision Record | EDR-001-RET-HYBRID | Governing retrieval architecture decision |
| RTM | RTM-RET-01 | Retrieval traceability matrix |
| Architecture Reference | ARCH-RET-01 | Retrieval architecture reference |
| Acceptance Criterion | AC-RET-001 | First canonical retrieval acceptance criterion |
| Benchmark Suite | BM-RET-001 | First canonical retrieval benchmark scaffold |
| Requirement Family | REQ-RET-001 .. REQ-RET-00N | Retrieval requirements family |
| ADR Family | ADR-002 .. ADR-005 | Embedding, chunking, metadata, reranking decisions |
| Repository Boundary | src/retrieval/ | Retrieval implementation boundary |
| Integration Test Boundary | tests/integration/retrieval/ | Retrieval integration validation boundary |
| Roadmap Reference | docs/study14/roadmap/ | Study 14 execution roadmap location |
| Dependency Reference | docs/study14/dependency-graph/ | Study 14 dependency graph location |

## 4. Requirement Inventory

| Requirement ID | Requirement Statement | Source | Governing EDR | Related AC | Related Benchmark | Related Architecture Ref |
|---|---|---|---|---|---|---|
| REQ-RET-001 | The retrieval pipeline shall support hybrid retrieval using sparse and dense signals. | Study 14 | EDR-001-RET-HYBRID | AC-RET-001 | BM-RET-001 | ARCH-RET-01 |
| REQ-RET-002 | The retrieval pipeline shall remain compatible with the frozen baseline v0.2.0. | Study 14 | EDR-001-RET-HYBRID | AC-RET-001 | BM-RET-001 | ARCH-RET-01 |
| REQ-RET-003 | The retrieval pipeline shall be traceable from requirement to benchmark. | Study 14 | EDR-001-RET-HYBRID | AC-RET-001 | BM-RET-001 | ARCH-RET-01 |
| REQ-RET-004 | The retrieval pipeline shall support Arabic and English academic content. | Study 14 | EDR-001-RET-HYBRID | AC-RET-001 | BM-RET-001 | ARCH-RET-01 |
| REQ-RET-005 | The retrieval pipeline shall support feature-flagged enhancement for later releases. | Study 14 | EDR-001-RET-HYBRID | AC-RET-001 | BM-RET-001 | ARCH-RET-01 |

## 5. Acceptance Criteria Trace Map

| AC ID | Acceptance Criterion | Linked Requirement(s) | Validation Artifact(s) | Pass Condition |
|---|---|---|---|---|
| AC-RET-001 | The minimal hybrid retrieval core is implemented for v0.3. | REQ-RET-001, REQ-RET-002, REQ-RET-004, REQ-RET-005 | BM-RET-001, integration retrieval tests | Core pipeline present and traceable |
| AC-RET-002 | The retrieval pipeline is measurable with Recall@10, MRR, and NDCG@10. | REQ-RET-003 | BM-RET-001 | Metrics are defined and executable |
| AC-RET-003 | Retrieval artifacts preserve traceability to the governing EDR. | REQ-RET-003 | RTM-RET-01, repository docs, tests | EDR references exist in artifacts |
| AC-RET-004 | Deferred features remain behind feature flags by default. | REQ-RET-005 | EDR-001-RET-HYBRID, tests | Flags are present and default OFF |

## 6. Architecture Reference Map

| Architecture Ref | Scope | Governing Requirement(s) | Notes |
|---|---|---|---|
| ARCH-RET-01 | Retrieval architecture reference for Study 14 | REQ-RET-001, REQ-RET-002, REQ-RET-003, REQ-RET-004, REQ-RET-005 | Must remain aligned with EDR-001 |

## 7. Benchmark Trace Map

| Benchmark ID | Purpose | Measures | Linked AC | Linked Requirement(s) |
|---|---|---|---|---|
| BM-RET-001 | Baseline retrieval benchmark scaffold | Recall@10, MRR, NDCG@10, P95 Latency | AC-RET-001, AC-RET-002, AC-RET-003, AC-RET-004 | REQ-RET-001 .. REQ-RET-005 |

## 8. Repository Trace Map

| Repository Artifact | Expected Content | Trace Requirement |
|---|---|---|
| src/retrieval/README.md | Retrieval boundary and EDR linkage | Must reference EDR-001-RET-HYBRID and RTM-RET-01 |
| tests/integration/retrieval/README.md | Retrieval integration boundary and AC linkage | Must reference AC-RET-001 and RTM-RET-01 |
| src/retrieval/* | Retrieval implementation modules | Must expose EDR identifier |
| tests/integration/retrieval/* | Retrieval integration tests | Must expose AC/REQ identifiers |

## 9. ADR Trace Map

| ADR ID | Subject | Trace Link |
|---|---|---|
| ADR-002 | Embedding Strategy | Must trace to REQ-RET-001, REQ-RET-004 |
| ADR-003 | Chunking Strategy | Must trace to REQ-RET-001, REQ-RET-004 |
| ADR-004 | Metadata Strategy | Must trace to REQ-RET-003 |
| ADR-005 | Reranking Strategy | Must trace to REQ-RET-001, REQ-RET-003 |

## 10. Closure Rules

RTM-RET-01 is considered operationally complete when all of the following are true:

1. Every `REQ-RET-*` item has a governing EDR.
2. Every `AC-RET-*` item maps to one or more requirements.
3. Every benchmark maps to one or more acceptance criteria.
4. Every repository artifact exposes the trace identifiers.
5. Every ADR traces back to the governing retrieval requirements.
6. The architecture reference and roadmap reference are consistent with the decision record.

## 11. Governance Note

This matrix is a governance artifact. It does not define the retrieval architecture by itself; it only binds the retrieval architecture, requirements, tests, benchmarks, and repository boundary into a single traceable structure.
