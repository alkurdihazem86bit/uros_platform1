# EDR-002-BM-V2 — Benchmark v2 Expansion Strategy

**Status:** Official Draft (Pending Execution)  
**Type:** Engineering Decision Record (EDR)  
**Study:** Study 14 — U-ROS Official Engineering Baseline Package  
**Decision ID:** EDR-002-BM-V2

## 1. Context
U-ROS requires a robust benchmark of ≥100 queries to thoroughly evaluate retrieval and ranking performance across Arabic, English, and mixed-language domains. 
Currently, the official frozen baseline (v1) contains only 10 canonical queries. An initial candidate set for v2 (`eval/benchmark_dataset_v2_candidates.jsonl`) was scanned and found to contain only 10 queries[cite: 15] lacking essential metadata such as explicit language (`lang`) and academic domain (`domain`)[cite: 13, 14].

## 2. Decision
1. **Freeze v1:** The v1 benchmark (10 queries) and its associated qrels remain the frozen baseline for structural validation and conditional v0.3 readiness.
2. **Mandate Expansion Study:** Benchmark v2 cannot be generated from the current candidates alone. A formal Benchmark Expansion Study (S14-BM-EXP-001) is required to source, curate, and enrich ≥100 queries.
3. **Traceability:** The expansion must be documented and mapped in the Requirements Traceability Matrix (RTM) under `REQ-BM-100Q` and `REQ-BM-EXP-001`.

## 3. Consequences
- **Positive:** Protects the integrity of the evaluation pipeline from unverified or statistically insignificant query sets. Enforces metadata quality.
- **Negative:** Delays the official availability of Benchmark v2 until the expansion study is executed.
- **Release Impact:** v0.3 release readiness is evaluated against the structural execution of v1, decoupling it from the immediate delivery of v2.

## 4. Traceability Links
- **Governing RTM:** RTM-RET-01
- **Related Requirements:** REQ-BM-100Q, REQ-BM-EXP-001
- **Program Control:** ACT-0007 in Execution Backlog