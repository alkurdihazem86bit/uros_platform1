# BM-RET-001 — Retrieval Benchmark Scaffold

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01  
**Linked Acceptance Criteria:** AC-RET-001 .. AC-RET-004

## 1. Purpose

This benchmark scaffold provides the canonical evaluation surface for retrieval in Study 14.

## 2. Metrics

- Recall@10
- MRR
- NDCG@10
- P95 Latency

## 3. Benchmark Scope

- Arabic academic queries
- English academic queries
- Mixed Arabic-English queries
- Retrieval-only evaluation
- Regression sensitivity for indexing and retrieval changes

## 4. Expected Inputs

- Query set
- Relevance judgments
- Candidate retrieval outputs
- Trace identifiers (EDR, RTM, AC)

## 5. Expected Outputs

- Metric values
- Benchmark summary
- Regression comparison report
- Traceability references to AC-RET-001 .. AC-RET-004

## 6. Pass Condition

This benchmark passes when the retrieval core is measurable, repeatable, and traceable to the governing decision record.
