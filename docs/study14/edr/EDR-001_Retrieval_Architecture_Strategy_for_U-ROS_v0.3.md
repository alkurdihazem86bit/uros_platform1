# EDR-001 — Retrieval Architecture Strategy for U-ROS v0.3

**Status:** Proposed  
**Type:** Engineering Decision Record (EDR)  
**Study:** Study 14 — U-ROS Official Engineering Baseline Package  
**Decision ID:** EDR-001-RET-HYBRID

## 1. Decision

Adopt an **Evolutionary Hybrid Retrieval Architecture** whose initial implementation in v0.3 is a **Minimal Hybrid Retrieval pipeline** consisting of Sparse Retrieval, Dense Retrieval, Basic Hybrid Fusion, and Basic Reranking.

Advanced retrieval capabilities are deferred to later releases and enabled progressively through feature flags and governed architectural evolution.

## 2. Context

U-ROS is an Arabic–English academic research platform that depends on Retrieval-Augmented Generation (RAG) and hybrid retrieval. Baseline v0.2.0 is frozen and must remain unchanged. Study 14 defines the official engineering baseline package and its supporting artifacts.

## 3. Decision Drivers

| Driver | Why it matters | Evaluation outcome |
|---|---|---|
| Retrieval quality | U-ROS must return academically relevant sources with high precision and recall. | Strongly favors hybrid retrieval over pure sparse or pure dense. |
| Latency | Researchers need predictable response times. | Favors a shorter pipeline for v0.3. |
| Maintainability | The system must be easy to refactor and govern. | Favors minimal v0.3 scope. |
| Traceability | Study 14 requires clear requirement-to-module-to-test linkage. | Favors a simpler retrieval architecture with fewer moving parts. |
| Arabic support | Arabic morphology, normalization, and script handling are critical. | Favors a focused v0.3 core with language-specific optimization. |
| Evolutionary growth | The architecture must support later enhancement without redesign. | Favors a feature-flagged evolutionary path. |
| CI/CD stability | Regression protection and reproducibility are mandatory. | Favors incremental delivery over big-bang multi-stage design. |

## 4. Architecture Constraints

- Frozen baseline v0.2.0 must not be modified.
- Retrieval evolution must occur only through bridge-layer implementation.
- v0.3 must be testable and releasable independently.
- No breaking API changes are allowed in the retrieval domain without migration controls.
- Advanced retrieval features must remain disabled by default until benchmarked and approved.
- All new retrieval behavior must be traceable to requirements and acceptance criteria.

## 5. Considered Alternatives

### Alternative A — Evolutionary Hybrid Retrieval

Initial v0.3 implementation: Sparse Retrieval + Dense Retrieval + Basic Hybrid Fusion + Basic Reranking.

**Accepted** because it balances quality, complexity, maintainability, and release speed while preserving a clean evolutionary path.

### Alternative B — Full Multi-stage Retrieval in v0.3

All advanced retrieval capabilities are introduced immediately in v0.3.

**Rejected** because it introduces unnecessary orchestration complexity, higher regression risk, greater testing burden, and slower stabilization.

### Alternative C — Pure Sparse or Pure Dense Retrieval

Use only one retrieval paradigm in v0.3.

**Rejected** because hybrid retrieval consistently outperforms single-paradigm retrieval for robust academic search and multilingual use cases.

## 6. Evidence Typing

| Evidence | Source Type | Evidence Type | Strength |
|---|---|---|---|
| RAG scaling and hybrid retrieval survey | Academic / arXiv | Systematic Review | High |
| Multilingual retrieval study | Academic / arXiv | Peer-reviewed Research | High |
| Arabic RAG studies | Academic / ACL / arXiv | Peer-reviewed Research | High |
| Hybrid retrieval benchmark results | Academic / Benchmark Study | Experimental Evidence | High |
| Evolutionary Architecture guidance | Book / industry practice | Architectural Principles | Medium–High |
| Production RAG failure-mode guidance | Engineering case study | Practitioner Evidence | Medium |
| Production search documentation | Vendor documentation | Official Documentation | Medium |

## 7. Evidence Strength

The overall evidence strength for the decision is **High**.

## 8. Decision Matrix

| Criterion | Evolutionary Hybrid | Full Multi-stage | Pure Sparse / Pure Dense |
|---|---|---|---|
| Retrieval quality | High | Potentially high but unstable | Medium |
| Latency | Predictable | Higher risk | Predictable but weaker quality |
| Maintainability | High | Medium–Low | High |
| Complexity | Moderate | High | Low |
| Traceability | Strong | Weak–Moderate | Moderate |
| CI/CD suitability | Strong | Weak–Moderate | Strong |
| Evolutionary fit | Excellent | Poor | Poor |
| Arabic suitability | Strong | Mixed | Weak–Moderate |

## 9. Impact Matrix

| Impact Area | Expected Impact |
|---|---|
| Repository | Medium |
| Retrieval | High |
| Ranking | High |
| Embeddings | High |
| Testing | High |
| CI | High |
| Documentation | Medium |
| Execution Roadmap | Medium |
| Knowledge Layer | Medium |
| Release | Medium |

## 10. Risks

- Retrieval quality may be insufficient for some complex queries if advanced retrieval features are deferred too long.
- Arabic corpus growth may expose weaknesses in the chosen embedding and normalization strategy.
- Minimal v0.3 scope may underfit highly specialized scholarly domains at first release.

## 11. Mitigations

- Introduce Query Expansion and Query Rewriting behind feature flags in later releases.
- Keep the retrieval pipeline modular so embeddings can be replaced without redesign.
- Establish benchmark datasets for Arabic and English separately.
- Add domain-specific tuning only after baseline quality is measurable.

## 12. Architecture Principles

- Incremental evolution.
- Safe refactoring.
- Architectural traceability.
- Feature-flagged enhancement.
- Test-first growth.
- Backward compatibility with frozen baseline contracts.

## 13. Feature Flags Strategy

| Feature | Flag | Default in v0.3 |
|---|---|---|
| Query Expansion | FF_QUERY_EXPANSION | OFF |
| Query Rewriting | FF_QUERY_REWRITING | OFF |
| Adaptive Retrieval | FF_ADAPTIVE_RETRIEVAL | OFF |
| Context-Aware Retrieval | FF_CONTEXT_AWARE_RETRIEVAL | OFF |
| Session Awareness | FF_SESSION_AWARENESS | OFF |
| Domain-Aware Routing | FF_DOMAIN_AWARE_ROUTING | OFF |
| Knowledge Graph Retrieval | FF_KG_RETRIEVAL | OFF |

## 14. Release Strategy

- v0.3 ships with the minimal hybrid retrieval core only.
- Deferred capabilities are introduced only after benchmark validation.
- Each feature flag must have corresponding tests, benchmarks, and documentation updates before activation.
- Release promotion requires zero regression on frozen retrieval contracts.

## 15. Traceability References

### 15.1 Canonical IDs

| Artifact Type | Canonical ID | Scope |
|---|---|---|
| EDR | EDR-001-RET-HYBRID | Retrieval architecture decision for U-ROS v0.3 |
| Study | Study 14 | Official Engineering Baseline Package |
| RTM | RTM-RET-01 | Retrieval traceability matrix |
| Requirement | REQ-RET-001 .. REQ-RET-00N | Retrieval requirements family |
| Acceptance Criteria | AC-RET-001 .. AC-RET-00N | Retrieval acceptance criteria family |
| Architecture | ARCH-RET-01 | Retrieval architecture reference |
| ADR | ADR-002, ADR-003, ADR-004, ADR-005 | Downstream architectural decisions |
| Repository Root | src/retrieval/ | Retrieval implementation boundary |
| Integration Tests | tests/integration/retrieval/ | Retrieval integration validation |
| Benchmark Suite | benchmarks/retrieval/ | Retrieval performance and quality evaluation |
| Roadmap | docs/study14/06ExecutionRoadmap.md | Evolution and sequencing reference |
| Dependency Graph | docs/study14/05DependencyGraph.md | Dependency and coupling reference |

### 15.2 Bidirectional Traceability Rules

1. Every requirement in `REQ-RET-*` must reference `EDR-001-RET-HYBRID`.
2. Every `AC-RET-*` item must map to at least one `REQ-RET-*` requirement and one validation artifact.
3. Every retrieval module under `src/retrieval/` must expose the EDR identifier in its module-level documentation or metadata.
4. Every integration test under `tests/integration/retrieval/` must reference the EDR identifier and the requirement identifiers it validates.
5. Every benchmark under `benchmarks/retrieval/` must reference the EDR identifier and the metric definitions it measures.
6. The RTM must provide reverse links from requirements back to the EDR.
7. The roadmap and dependency graph must reference this EDR as the architectural decision anchor.
8. Related ADRs must remain semantically consistent with this EDR.

### 15.3 Path Conventions

- `docs/study14/` contains official Study 14 governance documents.
- `src/retrieval/` contains retrieval implementation artifacts.
- `tests/integration/retrieval/` contains retrieval integration validation.
- `benchmarks/retrieval/` contains retrieval benchmark definitions and golden sets.
- `docs/study14/06ExecutionRoadmap.md` contains the evolution sequence.
- `docs/study14/05DependencyGraph.md` contains dependency relationships.

### 15.4 Traceability Closure Rule

This EDR is considered traceability-complete only when the following are all true:

- The RTM exists and resolves all `REQ-RET-*` identifiers.
- The RTM resolves all `AC-RET-*` identifiers.
- Repository modules and tests reference the EDR ID.
- Benchmark artifacts reference the EDR ID.
- Roadmap and dependency graph references are present.
- Related ADRs are created and linked.

### 15.5 SSOT Governance Note

This EDR is not a replacement for RTM, repository documentation, tests, or benchmarks. It is the governance anchor that binds them into a single traceable decision surface.

## 16. ADR Relationships

- ADR-002 — Embedding Strategy
- ADR-003 — Chunking Strategy
- ADR-004 — Metadata Strategy
- ADR-005 — Reranking Strategy

## 17. Acceptance Criteria

- Recall@10 meets the target defined in the evaluation plan.
- NDCG@10 meets the target defined in the evaluation plan.
- MRR meets the target defined in the evaluation plan.
- P95 latency remains within the target threshold.
- Regression tests for retrieval pass with zero critical failures.
- Unit test coverage for retrieval components meets the target.
- Integration tests for retrieval pipeline pass.
- RTM coverage for retrieval requirements is complete.
- All traceability references are resolvable in both directions.

## 18. Status

**Proposed**

## 19. Consequences

### Positive

- Stable v0.3 release path.
- Clear architectural boundary.
- Stronger traceability and maintainability.
- Better fit for Arabic academic search.
- Lower risk than a full multi-stage rollout.

### Negative

- Advanced retrieval capabilities are delayed.
- Some complex queries may initially require later-stage enhancements.
- The initial release will not expose the full future retrieval vision.

### Trade-offs

- Accept slightly less architectural richness in v0.3 in exchange for higher reliability, stronger governance, and faster stabilization.

## 20. Future Evolution

- v0.4: enable query expansion and query rewriting behind feature flags after benchmark validation.
- v0.5: add adaptive retrieval, context-aware retrieval, and domain-aware routing where the data supports it.
- Later releases: introduce knowledge-graph-assisted retrieval and richer session-aware behavior without redesigning the core pipeline.
