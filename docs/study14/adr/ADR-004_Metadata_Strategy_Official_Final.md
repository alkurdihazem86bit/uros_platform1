# ADR-004 — Metadata Strategy

**Status:** Official  
**Governing EDR:** EDR-001-RET-HYBRID  
**Governing RTM:** RTM-RET-01  
**Related Benchmark:** BM-RET-001

## 1. Decision

Use a **traceability-first metadata strategy** for U-ROS v0.3. The metadata model must preserve document provenance, retrieval lineage, language information, document structure, and evaluation relevance. Metadata is treated as a first-class architectural concern rather than an auxiliary indexing detail.

## 2. Context

U-ROS is an academic search platform and therefore depends on accurate metadata to support retrieval, ranking, benchmark reproducibility, and governance traceability. Metadata is required to connect retrieved chunks back to the source document, the governing decision record, the RTM, the acceptance criteria, and the benchmark layer.

## 3. Decision Rationale

The metadata layer must satisfy the following requirements:

1. Preserve source provenance for every indexed chunk.
2. Support Arabic, English, and mixed-language content.
3. Carry structure-aware fields for section, subsection, and chunk location.
4. Support filtering and ranking without breaking traceability.
5. Enable benchmark reproducibility and regression comparison.
6. Remain extensible for later domain-specific metadata additions.

A traceability-first metadata strategy is the best fit for v0.3 because it supports governance, retrieval quality, and later architectural evolution without overcomplicating the initial release.

## 4. Considered Alternatives

### Alternative A — Traceability-First Metadata

Use rich metadata fields linked to provenance, structure, language, and traceability.

**Selected.**

**Reasons:**
- Strongest fit for Study 14 governance.
- Supports retrieval and evaluation.
- Preserves source-to-answer traceability.
- Easy to extend later.

### Alternative B — Minimal Metadata Only

Use only document ID and language.

**Rejected for v0.3.**

**Reasons:**
- Too weak for traceability.
- Insufficient for ranking, filtering, and benchmark reproducibility.
- Poor fit for academic search.

### Alternative C — Domain-Specific Metadata in v0.3

Add specialized field sets for many disciplines from the start.

**Rejected for v0.3.**

**Reasons:**
- Too much complexity for initial release.
- Harder to govern and benchmark.
- Better introduced later, if needed.

### Alternative D — Unstructured Metadata

Store metadata loosely without a canonical schema.

**Rejected.**

**Reasons:**
- Breaks traceability discipline.
- Weakens governance and reproducibility.
- Incompatible with the Study 14 SSOT model.

## 5. Selection Criteria

| Criterion | Importance |
|---|---|
| Traceability | High |
| Provenance | High |
| Arabic support | High |
| English support | High |
| Mixed-language support | High |
| Benchmark reproducibility | High |
| Filtering utility | High |
| Ranking utility | High |
| Extensibility | High |
| Maintainability | High |

## 6. Architectural Constraints

- Frozen baseline v0.2.0 must remain unchanged.
- Metadata must not be used to hide traceability gaps.
- Each indexed unit must preserve a stable provenance chain.
- Metadata schema changes must be versioned.
- Metadata must remain compatible with retrieval, benchmark, and repository governance artifacts.

## 7. Canonical Metadata Fields

The v0.3 metadata model should include at minimum the following fields:

| Field | Purpose |
|---|---|
| document_id | Stable document identifier |
| source_id | External or internal source identifier |
| chunk_id | Chunk-level identifier |
| parent_document_id | Parent document reference |
| section_title | Section-level structure anchor |
| subsection_title | Subsection-level structure anchor |
| language | Language tag or language mix indicator |
| domain | Academic domain or discipline tag |
| provenance | Source lineage information |
| trace_edr_id | Governing EDR reference |
| trace_rtm_id | RTM reference |
| trace_ac_id | Acceptance criterion reference |
| trace_benchmark_id | Benchmark reference |
| created_at | Indexing timestamp |
| updated_at | Last update timestamp |
| version | Metadata schema version |

## 8. Implementation Implications

The metadata strategy implies the following implementation rules:

1. Each chunk must have stable identifiers.
2. Each chunk must preserve source and parent lineage.
3. Each retrieval artifact must expose trace IDs in metadata or adjacent manifests.
4. Filtering and ranking logic may consume metadata, but must not break provenance.
5. Benchmark artifacts must record the metadata version used during evaluation.
6. Future metadata additions must be additive or versioned, not destructive.

## 9. Trace Links

| Artifact | Reference |
|---|---|
| Governing Decision | EDR-001-RET-HYBRID |
| Traceability Matrix | RTM-RET-01 |
| Acceptance Criteria | AC-RET-001 .. AC-RET-004 |
| Benchmark Scaffold | BM-RET-001 |
| Related ADRs | ADR-002, ADR-003, ADR-005 |
| Repository Boundary | src/retrieval/ |
| Integration Test Boundary | tests/integration/retrieval/ |

## 10. Consequences

### Positive

- Strong provenance and traceability.
- Better filtering and ranking support.
- Better benchmark reproducibility.
- Strong fit for academic governance.

### Negative

- More metadata fields to maintain.
- Requires schema discipline.

### Trade-offs

- Accept more structured metadata in exchange for stronger governance, reproducibility, and extensibility.

## 11. Future Evolution

Possible later evolution paths include:

- Domain-specific metadata extensions for disciplines such as medicine, engineering, law, and Islamic studies.
- Additional provenance fields for OCR and document conversion pipelines.
- Metadata-driven routing for adaptive retrieval.
- Metadata schema versioning policies for long-term reproducibility.

## 12. Status

**Official**

This ADR is traceable to the governing EDR and RTM and is intended to be used as the official metadata decision for Study 14.
