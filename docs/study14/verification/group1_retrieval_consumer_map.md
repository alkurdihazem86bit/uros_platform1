# Group 1 Retrieval Consumer Map

Date: 2026-08-06

## Consumer 1

File: src/api/main.py
Import: src.retrieval.retriever.AdvancedHybridRetriever
Construction: AdvancedHybridRetriever(collection, corpus_chunks, corpus_metadata)
Role: Retrieval integration and optional ONNX reranking
Decision: KEEP CURRENT NAME TEMPORARILY

## Consumer 2

File: src/generation/rag_pipeline.py
Import: src.retrieval.vector_store.AdvancedHybridRetriever
Construction: AdvancedHybridRetriever()
Role: Chroma ownership and intent-aware candidate selection
Decision: RENAME CLASS IN CONTROLLED CHANGE

## Consumer 3

File: tools/run_ablation.py
Import: uros_core.retriever.AdvancedHybridRetriever
Construction: Legacy uros_core retrieval path
Role: Ablation and benchmark execution
Decision: KEEP ISOLATED

## Naming Decision

src/retrieval/retriever.py:
    AdvancedHybridRetriever remains temporarily.

src/retrieval/vector_store.py:
    AdvancedHybridRetriever should become IntentAwareRetriever
    after characterization tests are added.

## Required Tests Before Rename

- constructor without arguments
- missing Chroma collection behavior
- general query result count
- intent-specific query result count
- metadata preservation
- empty collection behavior
- malformed or missing distances
- src/api retriever construction
- rag_pipeline retriever construction

## Restrictions

- No file movement.
- No deletion.
- No merge.
- No production rename before tests.
