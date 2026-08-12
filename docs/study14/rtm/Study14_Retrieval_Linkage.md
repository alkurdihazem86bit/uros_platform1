# Study 14 Retrieval Linkage Registry

**Purpose:** Link the completed Retrieval Decision Package to the ten official Study 14 Engineering Baseline documents without duplicating their content.

## Canonical Retrieval References

| Artifact | Canonical ID | Location |
|---|---|---|
| Engineering Decision Record | EDR-001-RET-HYBRID | docs/study14/edr/EDR-001_Retrieval_Architecture_Strategy_for_U-ROS_v0.3.md |
| Requirements Traceability Matrix | RTM-RET-01 | docs/study14/rtm/RTM-RET-01_Official.md |
| Acceptance Criterion | AC-RET-001 | docs/study14/criteria/AC-RET-001.md |
| Benchmark | BM-RET-001 | docs/study14/benchmarks/BM-RET-001.md |
| Architecture Reference | ARCH-RET-01 | docs/study14/ARCH-RET-01.md |
| Embedding ADR | ADR-002 | docs/study14/adr/ADR-002_Embedding_Strategy.md |
| Chunking ADR | ADR-003 | docs/study14/adr/ADR-003_Chunking_Strategy.md |
| Metadata ADR | ADR-004 | docs/study14/adr/ADR-004_Metadata_Strategy.md |
| Reranking ADR | ADR-005 | docs/study14/adr/ADR-005_Reranking_Strategy.md |

## Official Document Link Map

| Official Document | Required Linkage |
|---|---|
| 01MasterBaseline.md | Baseline remains frozen; no retrieval implementation change. |
| 02ResearchTraceability.md | Link EDR, RTM, REQ, AC, BM, and repository traceability. |
| 03RepositoryArchitecture.md | Link retrieval repository boundary and architecture reference. |
| 04ImplementationMatrix.md | Link retrieval requirements to modules, tests, and version target. |
| 05DependencyGraph.md | Link immediate and deferred retrieval dependencies. |
| 06ExecutionRoadmap.md | Link v0.3 Minimal Hybrid scope and deferred features. |
| 07AcceptanceCriteria.md | Link measurable retrieval acceptance criteria. |
| 08RiskRegister.md | Link retrieval, Arabic, regression, and baseline risks. |
| 09GapAnalysis.md | Link deferred retrieval capabilities and version classification. |
| 10v0.3Readiness.md | Link retrieval readiness evidence and go/no-go status. |

## Change-Control Rule

This registry is a linkage artifact. It must not be used to modify frozen v0.2.0 semantics. Any change to the retrieval decision requires a new or revised EDR and corresponding RTM update.
