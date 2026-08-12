# BM-RET-001 v2 — Benchmark Design for ≥100 Queries

## 1. Purpose
Define Benchmark v2 (BM-RET-001 v2) as a versioned extension of Benchmark v1 to provide ≥100 queries across Arabic, English, and mixed-language academic usage, aligned with Study 14 requirements and governance rules.

## 2. Relationship to v1
- v1: 10 canonical queries (baseline, frozen).
- v2: Extended query set ≥100 queries, derived from `eval/benchmark_dataset_v2_candidates.jsonl`, governed by BM-RET-001 and 07AcceptanceCriteria.
- v1 remains unchanged; v2 is used for expanded evaluation and v0.3 readiness.

## 3. Source Dataset
- Primary source: `eval/benchmark_dataset_v2_candidates.jsonl` (candidate queries, status: DRAFT_NOT_OFFICIAL in v2_review).
- Current Context: Initial scan shows only 10 candidates available, lacking explicit language and domain fields. Massive expansion and metadata enrichment are required.
- Selection rules:
  - Queries must reflect U-ROS usage scenarios (Arabic/English/mixed academic queries).
  - Must pass language, encoding, and normalization checks (Study 14 AcceptanceCriteria).
  - Must be traceable to Study 14 and RTM (REQ-BM-100Q, REQ-GOV-TRACE).

## 4. Governance Rules
- Any change to v2 queries creates a new minor version (e.g., v2.1, v2.2) documented in this file.
- v1 queries remain untouched.
- v2 adoption requires:
  - Documented selection from v2_candidates.
  - Updated RTM entries marking REQ-BM-100Q as PARTIAL/GO.
  - Updated Program Control (00_PROGRAM_CONTROL.md) reflecting v2 design and state.

## 5. Study 14 — Benchmark Expansion Study S14-BM-EXP-001
Given that `benchmark_dataset_v2_candidates.jsonl` currently contains only 10 candidate queries and lacks explicit language/domain metadata, BM-RET-001 v2 REQUIRES this dedicated expansion study.

### 5.1 Objectives
- **Volume**: Increase the candidate pool and finalize an official benchmark dataset of ≥100 queries.
- **Coverage**: Ensure representative distribution across languages (Arabic, English, mixed) and query types (academic, factual, methodological, domain-specific).
- **Enrichment**: Establish a strict metadata enrichment pipeline to attach `lang`, `domain`, and `query_type` to every query.

### 5.2 Data Sources
New queries must be drawn from controlled and verifiable sources:
- **Usage Logs**: Anonymized, historically extracted queries from U-ROS system interactions (if available).
- **Curated Academic Corpora**: Manually curated queries mapped directly to the U-ROS master document corpus.
- **External Benchmarks**: Publicly available, high-quality IR datasets that map semantically to U-ROS domains.

### 5.3 Ethics & Licensing
- **Licensing Compliance**: No external sources may be used without explicit, compatible open-source/academic licenses.
- **Data Privacy**: No personally identifiable information (PII) or sensitive data may be included without explicit consent.
- **Academic Integrity**: Queries must reflect authentic research needs, avoiding biased or synthetic artifacts that do not represent real human usage.

### 5.4 Quality Evaluation Methodology
- **Human Review**: Queries will undergo manual sampling and review to ensure clarity, intent, and lack of ambiguity.
- **Answerability**: Preliminary retrieval testing must confirm that the query is answerable given the current U-ROS index (i.e., avoiding zero-hit unanswerable noise unless explicitly testing abstention).
- **Deduplication**: Strict algorithmic and semantic deduplication to prevent near-duplicate inflation of benchmark scores.

Until this expansion study is executed and its results formally adopted, BM-RET-001 v2 remains a design-only artifact.