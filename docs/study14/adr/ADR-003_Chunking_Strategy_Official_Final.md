# ADR-003 — Chunking Strategy

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01  
**Related Benchmark:** BM-RET-001

## 1. Decision

Use a **semantic chunking strategy with hierarchical fallback** for U-ROS v0.3. The default chunking layer must preserve document structure, section boundaries, and academic context while producing retrieval units suitable for the minimal hybrid retrieval pipeline.

## 2. Context

U-ROS serves academic research content in Arabic and English. Academic documents often contain structured sections, methodology blocks, citations, formulas, tables, and long-form arguments. Chunking is therefore not a purely technical preprocessing step; it is a retrieval-quality control point that directly affects recall, ranking, traceability, and context assembly.

## 3. Decision Rationale

The chunking layer must satisfy the following requirements:

1. Preserve semantic units rather than arbitrary token windows.
2. Respect headings, sections, paragraphs, lists, and citation-bearing structures.
3. Remain compatible with Arabic and English documents.
4. Support later hierarchical expansion when a child chunk requires more context.
5. Preserve traceability from chunk to source document.
6. Avoid over-fragmentation that harms retrieval quality.

Semantic chunking with hierarchical fallback is the best fit for v0.3 because it balances retrieval precision, context preservation, and implementation simplicity.

## 4. Considered Alternatives

### Alternative A — Semantic Chunking with Hierarchical Fallback

Chunk documents by meaning and structure, and retain access to parent context when needed.

**Selected.**

**Reasons:**
- Preserves academic structure.
- Improves retrieval relevance.
- Supports citations and reasoning.
- Works well for Arabic and English scholarly documents.

### Alternative B — Fixed-Sized Token Chunking

Split documents into equal token windows.

**Rejected for v0.3.**

**Reasons:**
- Breaks semantic units.
- Weak for academic citations and methodological passages.
- Often harms retrieval relevance in structured scholarly content.

### Alternative C — Sentence-Only Chunking

Split documents by sentences only.

**Rejected for v0.3.**

**Reasons:**
- Too fine-grained for many academic contexts.
- Can fragment tables, equations, and methodology blocks.
- Often produces poor parent-context coherence.

### Alternative D — Mixed Strategy Without Hierarchy

Use multiple chunking styles but without parent-child context recovery.

**Rejected for v0.3.**

**Reasons:**
- Adds complexity without guaranteeing context recovery.
- Harder to benchmark and trace.
- Weakens future maintenance.

## 5. Selection Criteria

| Criterion | Importance |
|---|---|
| Semantic integrity | High |
| Academic structure preservation | High |
| Arabic compatibility | High |
| English compatibility | High |
| Traceability | High |
| Benchmark compatibility | High |
| Maintainability | High |
| Hierarchical expansion support | High |

## 6. Architectural Constraints

- Frozen baseline v0.2.0 must remain unchanged.
- Chunking must not destroy source-document traceability.
- Chunk boundaries must be reproducible.
- Chunking logic must remain independent from the retrieval model.
- Future chunking refinements must be possible without breaking traceability contracts.

## 7. Implementation Implications

The chunking strategy implies the following implementation rules:

1. Chunking should use section and paragraph boundaries as first-class signals.
2. Long sections may be subdivided only when needed for retrieval practicality.
3. Parent-document references must be retained for context expansion.
4. Each chunk must carry metadata linking it back to the source document and section.
5. Benchmarks must measure chunking impact on retrieval quality and regression behavior.
6. Arabic and English documents must be handled with the same governance rules, while allowing language-aware heuristics.

## 8. Trace Links

| Artifact | Reference |
|---|---|
| Governing Decision | EDR-001-RET-HYBRID |
| Traceability Matrix | RTM-RET-01 |
| Acceptance Criteria | AC-RET-001 .. AC-RET-004 |
| Benchmark Scaffold | BM-RET-001 |
| Related ADRs | ADR-002, ADR-004, ADR-005 |
| Repository Boundary | src/retrieval/ |
| Integration Test Boundary | tests/integration/retrieval/ |

## 9. Consequences

### Positive

- Better preservation of academic meaning.
- Stronger retrieval quality for methodologically dense texts.
- Improved support for Arabic and English scholarly documents.
- Better compatibility with citation-rich content.

### Negative

- More preprocessing complexity than a simple fixed-window strategy.
- Requires careful implementation to preserve reproducibility.

### Trade-offs

- Accept moderately higher preprocessing complexity in exchange for stronger semantic integrity and better retrieval quality.

## 10. Future Evolution

Possible later evolution paths include:

- Domain-specific chunking heuristics for classical Arabic texts.
- Table-aware and figure-aware chunking for technical and scientific PDFs.
- Adaptive chunk size policies based on document type.
- Hierarchical chunk expansion policies tuned by benchmark results.

## 11. Status

**Official**

This ADR is traceable to the governing EDR and RTM and is intended to be used as the official chunking decision for Study 14.
