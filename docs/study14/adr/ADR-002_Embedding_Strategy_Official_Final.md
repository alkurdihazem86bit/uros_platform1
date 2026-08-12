# ADR-002 — Embedding Strategy

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01  
**Related Benchmark:** BM-RET-001

## 1. Decision

Use a **multilingual embedding strategy** as the default embedding layer for U-ROS v0.3, with explicit support for Arabic and English academic text. The embedding layer must be modular so that future domain-specific or language-specialized embeddings can be introduced without redesigning the retrieval pipeline.

## 2. Context

U-ROS serves academic researchers working across Arabic and English content. The retrieval architecture is evolutionary and begins with a minimal hybrid retrieval core in v0.3. Embedding quality is therefore a critical dependency for retrieval recall, ranking quality, multilingual robustness, and future extensibility.

## 3. Decision Rationale

The embedding layer must satisfy the following requirements:

1. Represent Arabic and English text in a shared retrieval space.
2. Support academic and scholarly language rather than only conversational text.
3. Allow future replacement or refinement without changing the retrieval contract.
4. Remain compatible with hybrid retrieval and reranking.
5. Preserve traceability to the governing decision, RTM, and benchmark artifacts.

A multilingual embedding strategy is the best fit for the initial v0.3 scope because it provides broad coverage while preserving the option to specialize later for domain-heavy or language-heavy workloads.

## 4. Considered Alternatives

### Alternative A — Multilingual Embeddings

Use a multilingual embedding model as the default embedding layer.

**Selected.**

**Reasons:**
- Covers Arabic and English in one representation space.
- Reduces operational complexity in v0.3.
- Supports mixed-language queries.
- Keeps the retrieval pipeline simpler and more stable.

### Alternative B — Arabic-only Embeddings

Use embeddings specialized for Arabic only.

**Rejected for v0.3.**

**Reasons:**
- Weak fit for English and mixed-language academic content.
- Increases maintenance complexity if a separate English path is needed.
- Restricts initial coverage too early.

### Alternative C — Domain-specific Embeddings Only

Use embeddings trained or tuned exclusively for a narrow academic domain.

**Rejected for v0.3.**

**Reasons:**
- Too narrow for a multi-disciplinary platform.
- Requires more evaluation data than is likely available in the first release.
- Better suited as a later optimization layer.

### Alternative D — Multiple Embedding Layers from v0.3

Deploy several specialized embeddings simultaneously.

**Rejected for v0.3.**

**Reasons:**
- Increases orchestration and benchmarking complexity.
- Makes traceability and maintenance harder.
- Conflicts with the minimal hybrid v0.3 implementation scope.

## 5. Selection Criteria

The selected embedding strategy must be evaluated against the following criteria:

| Criterion | Importance |
|---|---|
| Arabic coverage | High |
| English coverage | High |
| Mixed-language support | High |
| Academic relevance | High |
| Maintainability | High |
| Replaceability | High |
| Benchmark compatibility | High |
| Traceability | High |

## 6. Architectural Constraints

- The frozen baseline v0.2.0 must remain unchanged.
- Embedding strategy must not force changes to the retrieval architecture contract.
- The embedding layer must be independently replaceable.
- The embedding layer must remain compatible with feature-flagged future enhancements.
- Any future domain-specific embedding change must be recorded as a new decision or ADR revision.

## 7. Implementation Implications

The embedding strategy implies the following implementation rules:

1. Embedding generation must be abstracted behind a stable interface.
2. Retrieval and reranking modules must not depend on a specific vendor or model name in their core logic.
3. Benchmarking must separate Arabic, English, and mixed-language query sets.
4. Any future embedding specialization must preserve the same traceability contract.
5. Embedding replacement must not require a breaking change in repository structure.

## 8. Trace Links

| Artifact | Reference |
|---|---|
| Governing Decision | EDR-001-RET-HYBRID |
| Traceability Matrix | RTM-RET-01 |
| Acceptance Criteria | AC-RET-001 .. AC-RET-004 |
| Benchmark Scaffold | BM-RET-001 |
| Related ADRs | ADR-003, ADR-004, ADR-005 |
| Repository Boundary | src/retrieval/ |
| Integration Test Boundary | tests/integration/retrieval/ |

## 9. Consequences

### Positive

- Broad language coverage for Arabic and English.
- Lower initial complexity.
- Better fit for mixed-language scholarly queries.
- Easier evolution toward specialized embeddings later.

### Negative

- May underperform a specialized model in niche subdomains.
- May require later tuning if Arabic scholarly retrieval needs stronger specialization.

### Trade-offs

- Accept general multilingual robustness in v0.3 in exchange for faster delivery and simpler architecture.

## 10. Future Evolution

Possible later evolution paths include:

- Domain-specific embeddings for high-volume academic fields.
- Arabic-specialized embeddings for heritage or classical Arabic collections.
- Separate embedding profiles for scholarly metadata versus full-text passages.
- Embedding A/B testing under feature flags.

## 11. Status

**Official**

This ADR is traceable to the governing EDR and RTM and is intended to be used as the official embedding decision for Study 14.
