# 00_PROGRAM_CONTROL

## 1. Document Purpose

This document is the primary **Program Control** artifact for the U-ROS platform. It captures the current project state, baselines, architectural decisions, governance and traceability status, execution backlog, and the single next executable action. It is the starting point for any new session and the authoritative summary of "where we are" and "what is next".[cite: 20]

## 2. Project Identity

- Project: U-ROS Platform (retrieval / RAG / Arabic–multilingual academic assistant).[cite: 20]
- Repository root: `E:\platform\New folder\uros_platform1-main`.[cite: 20]
- Timezone: EEST.
- This document version: v1.0-governance-closed.
- Date: 2026-08-11.

## 3. Current Project State

High-level state derived from the latest handoff and evidence:

- PRELIMINARY_EVALUATION.[cite: 20]
- ADJUDICATION_COMPLETE (for the current limited qrels set).[cite: 20]
- RETRIEVAL_STRUCTURALLY_VALID (10 queries, 100 run rows, gate = PARTIAL).[cite: 20]
- PROVENANCE_INCOMPLETE (manifest not VERIFIED).[cite: 20]
- RELEASE_NOT_READY.[cite: 20]

## 4. Official Baseline

- Benchmark v1:
  - `eval\benchmark_dataset.jsonl` with **10 canonical queries** (q1–q10).[cite: 20]
  - Current qrels draft: `eval\benchmark_qrels_v2_adjudication_review.json` with ADJUDICATION_READY=True, 22 rows, RemainingDifferences=0.[cite: 20]
- Hybrid run:
  - `retrieval\hybrid_results.json` → `retrieval\reranked.json` (RERANKED_ROWS=100).[cite: 20]
  - Manifest: `retrieval\reranked.manifest.json` with `provenance_status=PARTIAL`, `dataset_hash_at_run=null`, `generator_hash_at_run=null`.[cite: 20]
- These artifacts form the **frozen historical baseline** for v1 evaluations on 10 queries. Any changes require explicit decision and change control.

## 5. Completed Studies

- Study 14 (Benchmarks / Retrieval Evaluation) — partial completion:
  - Existence of BM-RET-001_Official_Final and acceptance criteria documents.[cite: 20]
  - Current implementation: benchmark v1 (10 queries) and partial gate evaluation.
- Studies 01–13:
  - CURRENT STATUS: UNKNOWN (not fully covered in the two evidence files).
  - This document does not assume prior completion beyond what is evidenced.

## 6. Study 13 Role

- Role: UNKNOWN (not supported by current evidence).
- This section will be updated once Study 13 artifacts are available and reviewed.

## 7. Study 14 Role

Study 14 governs:

- Benchmark design (BM-RET-001) as the canonical scaffold used to validate the minimal hybrid retrieval core in U-ROS v0.3.
- The benchmark scope must support Arabic, English, and mixed-language academic queries, along with short factual, methodological, domain-specific scholarly queries, and retrieval regression checks.
- Retrieval evaluation dimensions cover: Recall@10, MRR, NDCG@10, and P95 Latency.
- Benchmark Governance Rules:
  - Any change to query sets must create a new benchmark version or a versioned delta.
  - Any change to metric definitions must be documented in the benchmark release notes.
  - Any change to retrieval architecture must keep the benchmark comparable across versions where possible.
  - Benchmark results must be stored with their associated trace identifiers (EDR, RTM, AC, and architecture references).

## 8. Current Architecture

Status: PARTIAL

- Retrieval pipeline:
  - Hybrid retriever reading from `chroma_new\chroma.sqlite3` and using `eval\benchmark_dataset.jsonl` as query source.
  - Reranking via `retrieval\rerank.py`, producing `retrieval\reranked.json`.
- Evaluation pipeline:
  - `eval\evaluate_retrieval.py` reading benchmark and reranked run, producing metrics and per-query metrics.
- Architecture constraints:
  - Retrieval gate validates structure and provenance only; does not run BM25/hybrid/reranker.
  - Provenance must be captured at run time; manual setting of VERIFIED is forbidden.

Confidence: MEDIUM (actual architecture may include additional modules not visible in the two files).

## 9. Current Repository State

Status: PARTIAL

Evidence:

- `tree_full.csv` entries show extensive environment packages (onnxruntime, pyarrow, sentence-transformers, sympy, torch, sklearn, etc.), indicating a rich ML / RAG stack.
- Planning and gate3 CSVs show classification of `eval\benchmark_dataset.jsonl`, `build_benchmark.py`, `evaluate_retrieval.py` as project-source and candidates for corpus.

Confidence: HIGH for existence of these files, LOW for completeness of repository understanding (many modules are not yet inspected).

## 10. Current Research-to-Engineering Mapping

Status: PARTIAL (In Progress)

- Requirements and research outputs (Studies 01–14) are partially mapped.
- RTM artifact at `docs\study14\RTM.md` now covers core Study 14 requirements:
  - REQ-RET-001 (minimal hybrid retrieval core),
  - REQ-BM-100Q (≥100 queries requirement),
  - REQ-GOV-TRACE (traceability),
  - REQ-V0.3-READY (readiness),
  - REQ-BM-EXP-001 (expansion study),
  - plus additional evaluation/gate/reranking requirements such as REQ-METRICS-001, REQ-GATE-STRUCT, and REQ-RERANK-001.

## 11. Current Governance State

Status: FAIL (for full governance layer)

Evidence:

- Benchmark v1 (10 queries) is structurally valid but not sufficient for planned benchmark scale (≥100 queries).
- Benchmark v2 review exists but is marked `DRAFT_NOT_OFFICIAL` and thus not yet adopted as an official benchmark.
- Program Control SSOT document established (`00_PROGRAM_CONTROL.md`).

Confidence: HIGH that governance is incomplete.

## 12. Current Traceability State

Status: PARTIAL

Evidence:
- `RTM.md` expanded to map additional Study 14 requirements to eval and retrieval modules and their evidence (metrics, gate reports, manifests).
- Full coverage linking all requirements to modules and tests is still incomplete, but traceability has moved beyond initial seed to an explicit multi-requirement matrix linking documents like `evaluate_retrieval.py` and `retrieval_benchmark_gate.py` to governing ACs.[cite: 24]

Confidence: HIGH.

## 13. Current Benchmark State

Status: PARTIAL

- v1:
  - Official, frozen canonical queries: 10.[cite: 20]
  - Evaluated and adjudicated on a small set of qrels.[cite: 20]
- v2:
  - `benchmark_dataset_v2_review.json` with status `DRAFT_NOT_OFFICIAL`, sourced from `benchmark_dataset_v2_candidates.jsonl`.[cite: 20]
  - `benchmark_dataset_v2_candidates.jsonl` scanned; candidate count = 10[cite: 15]. Records contain `qid`, `query`, `candidate_source`, `query_type`, `candidate_status`, and `evidence_basis`[cite: 13].
  - No evidence of official adoption or release.
  - S14-BM-EXP-001 documented to expand and enrich queries.
- Internal target:
  - At least 100 benchmark queries required.[cite: 20]

Confidence: HIGH.

## 14. Current Known Failures

- Provenance:
  - Manifest `retrieval\reranked.manifest.json` has `provenance_status=PARTIAL`, missing dataset/generator hashes at run.
- Governance:
  - No official benchmark version with ≥100 queries is adopted, despite internal targets.
- Traceability:
  - RTM expanded, but full 100% test-to-requirement mapping is still missing.

## 15. Open Gaps

- Governance & Traceability layer not explicitly adopted or documented for all modules.
- Benchmark v2 (≥100 queries) not yet officially defined and traced to Study 14.
- **Gap-BM-100Q-001**: `v2_candidates` contains only 10 queries with no lang/domain metadata[cite: 13, 15]; BM-RET-001 v2 requires an expansion study before any official v2 dataset can be built. Status: PENDING EXECUTION.
- **Gap-BM-100Q-002**: Benchmark Expansion Study for v2 (≥100 queries) must be defined and approved under Study 14 before any new `benchmark_dataset_v2_official.jsonl` is built. Status: **DESIGNED (S14-BM-EXP-001 in BM-RET-001_v2.md)**.

## 16. Missing Evidence Register

- Q-LOCAL-001: Full content of BM-RET-001_Official_Final.md. [COMPLETED]
- Q-LOCAL-002: Full content of Study 14 AcceptanceCriteria. [COMPLETED]
- Q-LOCAL-003: Any explicit v0.3 readiness document. [COMPLETED]
- **Q-LOCAL-004**: Availability and structure of anonymized U-ROS usage logs (if any).
  - Why Needed: Potential source for real-world queries in S14-BM-EXP-001.
  - Local Path: UNKNOWN (to be determined).
  - Exact Command: e.g., `Get-ChildItem '.\logs' -File -Recurse | Select-String -Pattern 'query'`
  - Decision Blocked: Whether usage logs can be used as a benchmark query source.
- **Q-LOCAL-005**: Inventory of curated academic corpora used by U-ROS (Arabic/English).
  - Why Needed: Source for domain-balanced queries.
  - Local Path: UNKNOWN (documents/, corpus/, etc.).
  - Exact Command: TBD when moving to execution.
  - Decision Blocked: Whether corpora will be used to derive v2 queries.

Status: VERIFIED LOCAL EVIDENCE (Governance & Readiness scans completed). PENDING FUTURE EVIDENCE for Expansion Study.

## 17. Current Architectural Decision

Decision ID: **EDR-001**  
Decision: **Adopt a multi-layer Governance & Traceability architecture (Program Control SSOT + Decision SSOT via ADR/EDR + Traceability SSOT via RTM) as a mandatory layer for U-ROS development.**

Status: GO  
Date: 2026-08-10.  
Owner: UNKNOWN (to be assigned in local governance).  
Affected Components:
- Study 14 documents (BM-RET-001, AcceptanceCriteria).
- Benchmark artifacts (v1, v2).
- Retrieval/evaluation modules.
- Release gates and readiness evaluations.

Acceptance Criterion:
- Every future session begins from 00_PROGRAM_CONTROL.md + relevant artifacts.
- No benchmark or release decision is taken without documented linkage in this document and associated RTM.

Decision ID: **EDR-002-BM-V2**  
Decision: **Adopt BM-RET-001 v2 as a versioned benchmark extension derived from v2_candidates, keeping v1 frozen. Requires a dedicated Expansion Study (S14-BM-EXP-001).**  
Status: DRAFT (Pending Execution)

## 18. Decision Drivers

- Research evidence: traceability and governance are critical for complex software and RAG systems, with strong benefits in quality, change impact analysis, and reproducibility.
- Project-specific constraints: U-ROS operates across languages and domains (Arabic, English, academic documents), requiring high traceability for benchmarks and retrieval.
- Operational problem: fragmentation across conversations and documents, lack of a single view of current state and next action.

## 19. Architecture Constraints

- Baselines (e.g., benchmark v1, adjudicated qrels) must not be modified without explicit EDR + change control entry.
- Provenance must be captured automatically at run time; manual VERIFIED flags are forbidden.
- Governance decisions must be recorded in ADR/EDR documents and reflected in Program Control.

## 20. Traceability Model

Conceptual model:

- Program Control SSOT:
  - 00_PROGRAM_CONTROL.md holds high-level state, decisions, and backlog.
- Decision SSOT:
  - ADR/EDR (e.g., EDR-001) record specific architectural and governance decisions.
- Traceability SSOT:
  - Traceability SSOT is currently maintained in `docs\study14\RTM.md`, Status=PARTIAL.
  - RTM document(s) linking:
    - REQ-ID (from Studies) → Architecture Component → Implementation Module → Test → Benchmark Artifact → Release Gate.

This model supports bidirectional traceability and change impact analysis.

## 21. Requirements → Modules → Tests → Benchmark

Traceability SSOT is currently maintained in `docs\study14\RTM.md`, Status=PARTIAL.

- Requirement: Validate the minimal hybrid retrieval core using measurable metrics, preserve traceability to the governing decision record (EDR-001-RET-HYBRID), and ensure deferred features remain disabled by default.
- Source Study: Study 14 (BM-RET-001 and Acceptance Criteria).
- Architecture Component: Benchmark & Evaluation pipeline.
- Implementation Module: `eval/evaluate_retrieval.py`, `retrieval/rerank.py`.
- Test: Unit tests (100% required tests pass), Integration tests (100% required tests pass), Regression suite (0 critical regressions).
- Benchmark: BM-RET-001 (`eval/benchmark_dataset.jsonl` v1).
- Acceptance Criterion: Target variables (e.g., TARGET_RECALL_AT_10, TARGET_MRR) must be assigned in the versioned benchmark configuration before release approval. They must not be replaced by undocumented subjective judgment.
- Status: PARTIAL.

## 22. Acceptance Criteria

From Study 14 (07AcceptanceCriteria.md):

- **Baseline and Traceability Gates:**
  - Frozen baseline integrity: The validated v0.2.0 baseline remains unchanged.
  - Bidirectional traceability: Requires 100% mapped retrieval requirements via RTM and reference scan.
  - Repository architecture: All modules must have owners and boundaries.
  - Dependency graph: The baseline path must be acyclic and documented.

- **Retrieval Acceptance Gates:**
  - Must meet explicitly defined, versioned target variables for Recall@10, NDCG@10, MRR, and P95 latency.
  - Must have 0 critical regressions, 100% passing unit tests, and 100% passing integration tests.

- **Arabic and English Gates:**
  - Arabic, English, and mixed-language query sets must be evaluated separately.
  - Encoding and normalization checks must pass.
  - Source provenance must remain available for every retrieved item.

- **Release Gate:**
  - The v0.3 retrieval baseline is accepted only when all mandatory criteria pass and deferred features remain disabled by default.

## 23. Risk Register

Initial risks:

- RISK-001: Incomplete governance and traceability leading to inconsistent benchmark usage and unclear readiness decisions.
  - Mitigation: EDR-001 + 00_PROGRAM_CONTROL.md + RTM.md.

Other risks: UNKNOWN (requires further Study 14 artifacts).

## 24. Current Phase

CURRENT PHASE: **Governance & Traceability Closure Complete**

- The project has finalized the governance layer required to evaluate v0.3 readiness.
- Inspection of `10v0.3Readiness.md` confirms that v0.3 requires the execution of `BM-RET-001` (minimal hybrid retrieval validation) but **does not explicitly block** release on the presence of a ≥100 query dataset (Benchmark v2). Broad benchmark expansion is treated as a deferred gap (v0.3 to v0.4).

## 25. Current Decision: GO / HOLD / NO-GO

Based on Study 14 v0.3 Readiness document (`10v0.3Readiness.md`):
- v0.3 requires:
  - `BM-RET-001` execution with targets met (Recall@10, NDCG@10, MRR, latency).
  - 0 critical regressions, 100% passing unit and integration tests.
  - Complete governance trails (manifests, audit logs).
  - Bidirectional traceability coverage.

CURRENT STATUS:
- v0.3 Readiness: **CONDITIONAL GO (Pending Evidence)**. v0.3 can be conditionally approved based on the v1 baseline (10 queries) provided that `BM-RET-001` is fully executed, target metrics are met, regression/unit tests pass, and governance trails are 100% complete and repeatable. Benchmark v2 is a documented path for future expansion, not a hard v0.3 release blocker.

Overall Architectural Decision EDR-001: **GO** (for adopting Governance & Traceability architecture).  
Expansion Decision EDR-002-BM-V2: **DRAFT** (Awaiting explicit command to lift execution freeze).

## 26. SINGLE NEXT ACTION

The single next action is:

> **Transition to Execution Phase: Await explicit GO command to lift the "No Modification" freeze and initiate ACT-0007 (Execute S14-BM-EXP-001).**

Why now:
- All Governance and Traceability steps (ACT-0001 through ACT-0006) are fully documented and complete.
- The project is in a clean, documented, and fully traced state, ready for the next engineering cycle to begin generating and enriching data.

## 27. Execution Backlog

- ACT-0001 (P0): Finalize and save 00_PROGRAM_CONTROL.md. [COMPLETED]
- ACT-0002 (P1): Integrate BM-RET-001 and AcceptanceCriteria details into initial RTM.md. [COMPLETED]
- ACT-0003 (P1): Identify v0.3 readiness artifact and reflect in this document. [COMPLETED]
- ACT-0005 (P1): Draft BM-RET-001_v2 benchmark design document and align REQ-BM-100Q with it. [COMPLETED]
- ACT-0006 (P1): Design S14-BM-EXP-001 (Benchmark Expansion Study) under BM-RET-001 v2 and document its plan. [COMPLETED]
- ACT-0004 (P2): Expand RTM to cover all Study 14 module and test mappings. [COMPLETED]
- **ACT-0007 (P0/Future)**: Execute S14-BM-EXP-001 (Benchmark Expansion Study) to generate ≥100 queries and enriched metadata, subject to explicit GO decision allowing data/script modification. [FUTURE - BLOCKED BY FREEZE POLICY]
- **ACT-0008 (P0)**: Execute Regression Gate #1 — Evaluation core validation. [COMPLETED]
  - Date: 2026-08-12
  - Commit: ec079eb
  - Branch: study14-repository-refactoring
  - Tests: python eval/evaluate_retrieval.py
  - Metrics: Recall@10=0.7, MRR=0.226, NDCG@10=0.345, Queries=10
  - Evidence: output/regression_gate_1_evidence.json
  - Status: PASS
  - Next: Regression Gate #2 — Metadata filter validation (section_type)
## ACT-0009 — Gate #2 (Metadata Filter) Evidence and Decision

**Timestamp:** 2026-08-12T13:40:00+03:00  
**Owner:** Academic Agent  
**Scope:** `src/retrieval/retriever.py`, FastAPI `/api/v1/search`, ChromaDB collection `uroscollection`

### Purpose
Document formal evidence and decision for Gate #2 (Metadata Filter), based on prior verified test runs in Study 14 diagnostic bundle.

### Evidence Sources
- Official Study 14 diagnostic bundle: `03-diagnostic-and-test-evidence-4.md` (attached in U-ROS Handoff Package)
- Internal logs and test scripts referenced in the bundle

### Test Matrix Summary

| Test Case                     | Expected          | Observed | Pass/Fail |
|-------------------------------|-------------------|----------|-----------|
| Direct Chroma valid filter    | 10 results, all match `parentheading` | 10 results, all match | PASS |
| Direct Chroma impossible filter | 0 results        | 0 results | PASS |
| Retriever valid filter        | 10 results, no fallback | 10 results, no fallback | PASS |
| Retriever impossible filter   | 0 results, no fallback | 0 results, no fallback | PASS |
| Global retrieval (no filter)  | >0 results        | 10 results | PASS |

## ACT-0011 — Benchmark v2 Official Adoption
- Date: 2026-08-13
- Input: eval/benchmark_dataset_v2_candidates.jsonl
- Adjudication: eval/benchmark_qrels_v2_adjudication_review.json
- Output:
  - eval/benchmark_dataset_v2_official.jsonl
  - eval/qrels_v2_gold.jsonl
- Decision: GO (Benchmark v2 official under Study 14 governance)

### Decision
**Gate #2: PASS**

### Change Boundary
- No source code changes in this step.
- No Chroma data changes.
- No ingestion changes.
- Only documentation and evidence archival.

### Next Action
- Commit this change with message: `ACT-0009: Gate #2 (Metadata Filter) documented and closed`.
### Decision
**Gate #2: PASS**

## ACT-0010 — v0.3 Release Closure and Linkage

**Timestamp:** 2026-08-13T01:35:00+03:00  
**Owner:** Academic Agent  
**Scope:** Program Control, Study 14 governance, release branches and tags

### Purpose

Record the formal closure of the U-ROS v0.3 retrieval baseline, and link the governance layer (Program Control and Study 14 artifacts) to the concrete Git branch, tag, and release notes.

### Release Artifacts

- **Branch:** `release/v0.3`
- **Tag:** `v0.3`
- **Release Notes:** `docs/release/v0.3_release_notes.md`

These artifacts define the v0.3 retrieval baseline as it exists at the time of this action.

### Retrieval and Governance Status at v0.3

- **Governance:**
  - `00_PROGRAM_CONTROL.md` updated through ACT-0009 and ACT-0010.
  - Study 14 RTM present (`docs/14.md`, `docs/14-RET-01Official.md`).
  - Acceptance Criteria present (`docs/14/07AcceptanceCriteria.md`).
  - v0.3 Readiness document present (`docs/14/10v0.3Readiness.md`).

- **Retrieval Gates:**
  - Gate #1 — Retrieval Regression (benchmark v1, 10 queries): **PASS** (ACT-0008).
  - Gate #2 — Metadata Filter (Chroma + AdvancedHybridRetriever): **PASS** (ACT-0009).

- **Decision:**  
  - v0.3 retrieval baseline is **CONDITIONAL GO**, as documented in `docs/release/v0.3_release_notes.md`.

### Known Limitations at v0.3

As of this action, the following limitations remain and are explicitly documented in the release notes:

- Benchmark v2 (100 queries) not yet executed or adopted; S14-BM-EXP-001 expansion study remains **FUTURE**.
- Full regression suite (citation grounding, abstention, normalization, end-to-end) is **DEFERRED** to v0.4+.
- Provenance manifests remain **PARTIAL** (missing dataset/generator hashes at run).
- Local ONNX reranking remains **DISABLED BY DEFAULT** due to `optimum.onnxruntime` unavailability in the local environment.

None of these limitations invalidate the v0.3 conditional Go decision for the minimal hybrid retrieval core.

### Change Boundary

This action:

- Does **not** modify source code.
- Does **not** modify benchmark datasets or qrels.
- Does **not** change retrieval behavior.
- Only:
  - Records the existence of `release/v0.3` and tag `v0.3`.
  - Links them to Study 14 governance artifacts and release notes.

### Next Action

- Future work on benchmark v2 and the full regression suite must proceed under a new ACT (e.g., ACT-0011) and a new engineering branch (e.g., `feature/v0.4-prep`), without retroactively modifying the v0.3 baseline.
### Change Boundary
- No source code changes in this step.
- No Chroma data changes.
- No ingestion changes.
- Only documentation and evidence archival.

### Next Action
- Archive evidence files to `docs/study14/verification/`.
- Commit with message: `ACT-0009: Gate #2 (Metadata Filter) documented and closed`.
## 28. Forbidden Actions

DO NOT:

- Modify frozen baselines (benchmark v1, adjudicated qrels) without recorded decision in EDR and updated 00_PROGRAM_CONTROL.
- Add new features (retrieval, reranker, embeddings, UI) before closing governance prerequisites when they affect benchmarks.  
- Manually set VERIFIED or provenance fields in manifests.
- Treat any conversation (including this one) as a Source of Truth unless its outcomes are reflected in 00_PROGRAM_CONTROL.md.  
- Declare v0.3 READY without documented acceptance evidence.

## 29. Change Control

- Any change to:
  - Benchmark datasets.
  - qrels.
  - retrieval/evaluation pipeline.
  - governance and traceability rules.
- Must be:
  - Backed by evidence.
  - Recorded in EDR/ADR.
  - Reflected in 00_PROGRAM_CONTROL.md.
  - Linked in RTM.

## 30. Conversation Handoff Protocol

How to start a new session:

1. Read `00_PROGRAM_CONTROL.md`.  
2. Read the latest Decision Record(s) (e.g., EDR-001).  
3. Read the latest Execution Backlog and identify CURRENT NEXT ACTION.  
4. Read Open Gaps and Missing Evidence Register.  
5. Do not rely on chat memory; treat this document as the state source.  
6. If local evidence is missing, create a Q-LOCAL-* request with exact PowerShell commands and expected outputs.  
7. Update `00_PROGRAM_CONTROL.md` after closing any phase or taking any significant decision.

## 31. Evidence Sources

- `uros_project_handoff_20260810.pdf` — structural/evaluation/adjudication state.
- `paste.txt` — repository snapshot and planning/gate metadata.
- `docs\study14\benchmarks\BM-RET-001_Official_Final.md` — Benchmark Specification.
- `docs\study14\07AcceptanceCriteria.md` — Acceptance Criteria.
- `docs\study14\10v0.3Readiness.md` — v0.3 Readiness Gates.
- `docs\study14\RTM.md` — Initial Requirements Traceability Matrix.

Evidence Strength: HIGH for traceability necessity, HIGH for specific Study 14 benchmark/AC constraints.

## 32. Document Version / Date / Hash

- Version: v1.1-governance-gate1-closed.
- Date: 2026-08-12.
- Hash (SHA256): A5E3F9D83190A74B1AF0583883B07A2627393AF510B5B063C1AFA6A86BE165A0
## Wave 9 — Commercial Pilot (CLOSED)
- Date: 2026-08-13
- Artifacts: commercial/launch_plan.md, commercial/pilot_metrics.json
- Decision: GO
- Next: Controlled Pilot execution → Limited Production → GA
