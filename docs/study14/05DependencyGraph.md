# 05DependencyGraph.md — Study 14 Dependency Graph

**Status:** Official  
**Scope:** Study 14 — U-ROS Official Engineering Baseline Package  
**Purpose:** Define the dependency relationships among the retrieval decision artifacts, repository boundaries, and deferred evolution paths.

## 1. Purpose

This document defines the official dependency graph for Study 14. It captures the order in which artifacts depend on one another, separates immediate work from deferred work, and preserves the frozen baseline boundary.

## 2. Graph Principles

1. Dependency direction flows from governing decisions to implementation and validation.
2. The frozen baseline v0.2.0 remains outside the dependency mutation path.
3. Immediate artifacts must be fully traceable and executable.
4. Deferred artifacts must remain disabled or isolated until formally promoted.
5. Every dependency must have a traceable reverse link through RTM-RET-01.

## 3. Core Dependency Chain

The principal Study 14 dependency chain is:

EDR-001-RET-HYBRID → RTM-RET-01 → AC-RET-001 → BM-RET-001 → ADR-002 / ADR-003 / ADR-004 / ADR-005 → Repository/Tests

This chain reflects the governance order:
- the decision is established first,
- the traceability matrix binds requirements and validation,
- acceptance criteria define measurable success,
- the benchmark scaffold defines measurable evaluation,
- ADRs define the supporting implementation policies,
- repository and tests consume the resulting contracts.

## 4. Immediate Dependencies

The following are immediate and required for Study 14 closure:

| Artifact | Depends On | Why |
|---|---|---|
| RTM-RET-01 | EDR-001-RET-HYBRID | RTM derives trace links from the governing decision. |
| AC-RET-001 | EDR-001-RET-HYBRID, RTM-RET-01 | Acceptance criteria must map to the decision and trace matrix. |
| BM-RET-001 | EDR-001-RET-HYBRID, RTM-RET-01, AC-RET-001 | Benchmarking must measure the accepted criteria. |
| ARCH-RET-01 | EDR-001-RET-HYBRID, RTM-RET-01 | Architecture reference must remain aligned with the decision and traceability. |
| ADR-002 | EDR-001-RET-HYBRID, RTM-RET-01 | Embedding policy must remain traceable to the decision and requirements. |
| ADR-003 | EDR-001-RET-HYBRID, RTM-RET-01 | Chunking policy must remain traceable to the decision and requirements. |
| ADR-004 | EDR-001-RET-HYBRID, RTM-RET-01 | Metadata policy must remain traceable to the decision and requirements. |
| ADR-005 | EDR-001-RET-HYBRID, RTM-RET-01 | Reranking policy must remain traceable to the decision and requirements. |
| src/retrieval/README.md | EDR-001-RET-HYBRID, RTM-RET-01 | Repository boundary must expose governance anchors. |
| tests/integration/retrieval/README.md | EDR-001-RET-HYBRID, RTM-RET-01, AC-RET-001 | Integration boundary must reference validation anchors. |

## 5. Deferred Dependencies

The following are deferred and must remain disabled by default in v0.3:

| Deferred Capability | Depends On | Status | Reason for Deferral |
|---|---|---|---|
| Query Expansion | EDR-001-RET-HYBRID, BM-RET-001, future benchmark evidence | Deferred | Requires additional tuning and benchmark proof. |
| Query Rewriting | EDR-001-RET-HYBRID, BM-RET-001, future benchmark evidence | Deferred | Adds complexity beyond the minimal v0.3 scope. |
| Adaptive Retrieval | EDR-001-RET-HYBRID, benchmark-driven governance | Deferred | Needs data-driven policy selection. |
| Context-Aware Retrieval | EDR-001-RET-HYBRID, session governance | Deferred | Requires stable session semantics. |
| Session Awareness | EDR-001-RET-HYBRID, governance and evaluation | Deferred | Better introduced after baseline stabilization. |
| Domain-Aware Routing | EDR-001-RET-HYBRID, benchmark evidence, metadata maturity | Deferred | Needs mature metadata and usage data. |
| Knowledge-Graph-assisted Retrieval | EDR-001-RET-HYBRID, future architecture decisions | Deferred | Outside v0.3 scope. |

## 6. Validation Dependencies

| Validation Artifact | Depends On | Notes |
|---|---|---|
| AC-RET-001 | EDR-001-RET-HYBRID, RTM-RET-01 | Validates the minimal hybrid retrieval core. |
| AC-RET-002 | RTM-RET-01, BM-RET-001 | Validates measurable retrieval quality. |
| AC-RET-003 | RTM-RET-01, EDR-001-RET-HYBRID | Validates traceability preservation. |
| AC-RET-004 | EDR-001-RET-HYBRID, RTM-RET-01, BM-RET-001 | Validates that advanced features remain disabled by default. |

## 7. Repository Dependency Boundaries

| Repository Artifact | Dependency Position | Notes |
|---|---|---|
| src/retrieval/ | Consumes EDR, RTM, ADR policies | Retrieval implementation boundary. |
| tests/integration/retrieval/ | Consumes EDR, RTM, AC definitions | Integration validation boundary. |
| docs/study14/edr/ | Governing decision surface | Source of architectural decision record. |
| docs/study14/rtm/ | Traceability hub | Source of requirement and validation mappings. |
| docs/study14/criteria/ | Acceptance gate surface | Source of measurable success conditions. |
| docs/study14/benchmarks/ | Evaluation surface | Source of retrieval measurement protocol. |
| docs/study14/adr/ | Implementation policy surface | Source of support decisions. |

## 8. Reverse Traceability Rule

Every downstream artifact must be able to trace back to the governing decision.

- Repository modules trace back to EDR-001-RET-HYBRID.
- Tests trace back to AC-RET-001 and RTM-RET-01.
- Benchmarks trace back to BM-RET-001, AC-RET-001 .. AC-RET-004, and RTM-RET-01.
- ADRs trace back to EDR-001-RET-HYBRID and RTM-RET-01.

## 9. Update Policy

This dependency graph may only be updated through a formal governance change when one of the following occurs:

1. A new retrieval capability is promoted.
2. The benchmark scaffold is revised.
3. A new ADR is introduced.
4. The frozen baseline migration boundary changes under formal approval.

## 10. Closure Statement

Study 14 is structurally complete when:

- the immediate dependencies are present,
- the deferred dependencies are explicitly isolated,
- all artifacts maintain bidirectional traceability,
- and the frozen baseline remains unchanged.
