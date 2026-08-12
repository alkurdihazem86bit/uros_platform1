# Group 1 Bridge Plan

Date: 2026-08-06
Branch: study14-repository-refactoring
Baseline: v0.2.0

## Objective

Define safe boundaries between the canonical v0.3 src stack and the active isolated uros_core stack before any file movement.

## Runtime Stacks

### Canonical v0.3 Stack

- src/api/main.py
- src/retrieval/retriever.py
- src/retrieval/vector_store.py
- src/decision/router.py
- src/generation/rag_pipeline.py

### Legacy Active Stack

- uros_core/api/server.py
- uros_core/retriever.py
- uros_core/hybrid_search/hybrid_retriever.py
- uros_core/llm_routing/router.py

### Experimental Stack

- retrieval/hybrid_retriever.py

## Bridge Boundaries

### Retrieval

The bridge must define:

- query input contract
- result object contract
- metadata schema
- distance and score semantics
- top-k behavior
- filtering behavior
- reranking behavior
- fallback behavior

### Configuration

The bridge must isolate:

- Chroma path
- collection name
- embedding model
- reranker path
- runtime environment variables
- cache paths

### LLM Routing

The bridge must define:

- provider-neutral request shape
- response shape
- fallback behavior
- missing-key behavior
- error semantics

### Testing

Before movement or replacement, add or identify tests for:

- retrieval result shape
- metadata preservation
- empty retrieval results
- filtered retrieval fallback
- reranker unavailable
- LLM provider unavailable
- baseline invariants

## Migration Rules

- Do not move files yet.
- Do not delete uros_core.
- Do not import uros_core internals directly into new src modules.
- Do not modify main.py frozen boundaries.
- Do not change the v0.2.0 baseline.
- Implement adapters before replacement.
- Keep legacy and canonical tests separate until equivalence is demonstrated.

## Proposed Order

1. Document interfaces.
2. Identify existing tests for each interface.
3. Create adapter-only changes.
4. Run canonical src tests.
5. Run legacy uros_core tests.
6. Compare result contracts.
7. Only then consider controlled migration.

## Current Decision

src is the canonical v0.3 target.
uros_core remains active but isolated.
retrieval/hybrid_retriever.py remains experimental.
No destructive refactoring is authorized.

## Internal src Retrieval Finding

Date: 2026-08-06

- src/retrieval/retriever.py is a collection-query and optional ONNX reranking component.
- src/retrieval/vector_store.py is an intent-aware Chroma candidate retrieval component.
- Both files define AdvancedHybridRetriever, creating a class-name collision.
- The two get_raw_candidates methods have different retrieval-k semantics.
- vector_store.py currently ignores retrieve_k for final result count.
- No deletion or merge is authorized.
- A distinct class name and normalized retrieval contract are required before adapter work.

Decision:
- Keep both components temporarily.
- Treat retriever.py as reranking integration.
- Treat vector_store.py as intent-aware candidate retrieval.
- Rename only through a controlled, tested change.
