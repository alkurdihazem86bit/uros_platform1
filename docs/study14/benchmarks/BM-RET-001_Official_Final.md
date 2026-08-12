# BM-RET-001 — Retrieval Benchmark Scaffold

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01  
**Linked Acceptance Criteria:** AC-RET-001 .. AC-RET-004

## 1. Purpose

BM-RET-001 is the canonical benchmark scaffold for retrieval evaluation in Study 14. It defines the measurement surface used to validate the minimal hybrid retrieval core in U-ROS v0.3 and provides the shared reference for regression-sensitive evaluation.

## 2. Benchmark Objectives

The benchmark exists to answer the following questions:

1. Does the retrieval subsystem return relevant academic sources with acceptable quality?
2. Does the retrieval subsystem remain stable across changes to indexing, retrieval, or ranking?
3. Does the retrieval subsystem support Arabic, English, and mixed-language academic queries?
4. Does the retrieval subsystem preserve traceability to the governing decision record and RTM?
5. Can later retrieval enhancements be measured against a stable baseline?

## 3. Evaluation Dimensions

BM-RET-001 measures the retrieval subsystem across the following dimensions:

| Metric | Purpose | Expected Use |
|---|---|---|
| Recall@10 | Measures how often relevant items appear in the top 10 results. | Core retrieval quality indicator |
| MRR | Measures rank sensitivity for the first relevant result. | Ranking quality indicator |
| NDCG@10 | Measures graded ranking quality at depth 10. | Quality and ordering indicator |
| P95 Latency | Measures tail latency for retrieval requests. | Performance and responsiveness indicator |

## 4. Benchmark Scope

The benchmark must support the following query categories:

- Arabic academic queries.
- English academic queries.
- Mixed Arabic-English queries.
- Short factual queries.
- Methodological queries.
- Domain-specific scholarly queries.
- Retrieval regression checks after indexing or ranking changes.

## 5. Benchmark Inputs

| Input Artifact | Description |
|---|---|
| Query set | A controlled set of benchmark queries representative of U-ROS usage. |
| Relevance judgments | Human or curated relevance labels for benchmark evaluation. |
| Candidate retrieval outputs | Retrieved documents or passages from the hybrid pipeline. |
| Trace identifiers | EDR, RTM, AC, and architecture references attached to each evaluation run. |

## 6. Benchmark Outputs

| Output Artifact | Description |
|---|---|
| Metric report | Recall@10, MRR, NDCG@10, and P95 Latency results. |
| Regression report | Comparison against previous benchmark runs. |
| Traceability report | Links from benchmark results to EDR, RTM, and AC identifiers. |
| Run metadata | Timestamp, version, query set hash, and evaluation context. |

## 7. Benchmark Design Rules

1. The benchmark must be reproducible.
2. The benchmark must be query-set stable across runs unless explicitly versioned.
3. The benchmark must record the retrieval configuration being tested.
4. The benchmark must separate Arabic, English, and mixed-language results when possible.
5. The benchmark must be suitable for regression detection.
6. The benchmark must preserve alignment with AC-RET-001 and RTM-RET-01.

## 8. Acceptance Mapping

| AC ID | Benchmark Role |
|---|---|
| AC-RET-001 | Validates the minimal hybrid retrieval core. |
| AC-RET-002 | Validates that retrieval metrics are measurable. |
| AC-RET-003 | Validates traceability from benchmark to governing EDR. |
| AC-RET-004 | Validates that deferred features remain disabled by default. |

## 9. Traceability Mapping

| Artifact Type | Canonical Reference |
|---|---|
| Decision Record | EDR-001-RET-HYBRID |
| RTM | RTM-RET-01 |
| Acceptance Criteria | AC-RET-001 .. AC-RET-004 |
| Architecture Reference | ARCH-RET-01 |
| ADRs | ADR-002 .. ADR-005 |

## 10. Benchmark Governance Rules

- Any change to query sets must create a new benchmark version or a versioned delta.
- Any change to metric definitions must be documented in the benchmark release notes.
- Any change to retrieval architecture must keep the benchmark comparable across versions where possible.
- Benchmark results must be stored with their associated trace identifiers.

## 11. Pass Condition

BM-RET-001 is considered operationally useful when it can reliably measure retrieval quality, latency, and regression behavior for the minimal hybrid retrieval core while preserving traceability to the governing decision set.
