# RET-CHG-001 — Resolve Retrieval Class Collision

Date: 2026-08-06
Branch: study14-repository-refactoring
Baseline: v0.2.0

## Problem

Two different retrieval components inside src/retrieval defined the same class name:

- src/retrieval/retriever.py
- src/retrieval/vector_store.py

This created an internal class-name collision and obscured the responsibility of each component.

## Change

Renamed the class in vector_store.py:

AdvancedHybridRetriever -> IntentAwareRetriever

Updated:

- src/generation/rag_pipeline.py
- tests/retrieval/test_retrieval_contracts.py

## Scope

The change is limited to naming and import references.

No retrieval algorithm, ranking behavior, metadata behavior, or Chroma configuration was changed.

## Evidence

- Python compilation: PASS
- Characterization tests: 6/6 PASS
- Full pytest suite: 23/23 PASS
- git diff --check: PASS

## Non-goals

- No merge with uros_core.
- No file movement.
- No deletion.
- No change to v0.2.0.
- No retrieval behavior optimization.

## Decision

RET-CHG-001 is technically validated and ready for focused review.
