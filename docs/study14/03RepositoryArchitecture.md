# 03RepositoryArchitecture.md â€” U-ROS Repository Architecture

**Status:** Official  
**Study:** Study 14  
**Baseline:** v0.2.0 Frozen  
**Bridge:** Study 13  
**Decision Anchor:** EDR-001-RET-HYBRID

## 1. Purpose

This document defines the official repository architecture used to preserve the frozen baseline and support controlled Study 14 evolution.

## 2. Canonical Top-Level Layout

| Path | Ownership |
|---|---|
| `docs/` | Official baseline, Study 14, architecture, and governance documents. |
| `src/` | Executable platform and domain modules. |
| `tests/` | Unit, integration, regression, acceptance, and benchmark tests. |
| `ci/` | CI gates and validation workflows. |
| `schemas/` | Versioned data contracts and lineage schemas. |
| `configs/` | Configuration and environment bindings. |
| `artifacts/` | Generated validated outputs. |
| `release/` | Manifests, checksums, signatures, and release records. |
| `governance/` | Approvals, change control, and audit records. |
| `planning/` | Non-baseline planning and future work. |

## 3. Retrieval Boundary

The v0.3 retrieval boundary is:

```text
src/retrieval/
tests/integration/retrieval/
docs/study14/edr/
docs/study14/rtm/
docs/study14/criteria/
docs/study14/benchmarks/
```

The initial implementation is Minimal Hybrid Retrieval:

- Sparse Retrieval.
- Dense Retrieval.
- Basic Hybrid Fusion.
- Basic Reranking.

## 4. Module Boundary Rules

- Each module owns one primary concern.
- Cross-module calls must be explicit and tested.
- Future capabilities remain isolated from frozen baseline paths.
- Retrieval modules must expose traceability identifiers.
- Tests must trace to requirements and acceptance criteria.

## 5. Traceability References

- EDR: `EDR-001-RET-HYBRID`
- RTM: `RTM-RET-01`
- Architecture: `ARCH-RET-01`
- Acceptance: `AC-RET-001`
- Benchmark: `BM-RET-001`
- ADRs: `ADR-002` through `ADR-005`

## 6. Baseline Protection

The repository must prevent silent drift of v0.2.0. Any semantic change requires classification and formal migration approval.
