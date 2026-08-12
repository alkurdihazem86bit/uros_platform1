# Group 1 Refactoring Baseline

Date: 2026-08-06

## Scope

- src
- retrieval
- uros_core
- tests
- engineering
- pipelines

## Decision

- src is the canonical v0.3 implementation path.
- uros_core remains an active isolated legacy path.
- retrieval/hybrid_retriever.py remains experimental benchmark code.
- Generated Python bytecode is excluded.
- No files were moved, deleted, renamed, or merged.

## Verification

- Decision matrix rows: 12
- Pytest tests collected: 17
- Pytest result: PASS
- Pytest exit code: 0
- Baseline tag: v0.2.0
- Working branch: study14-repository-refactoring

## Next Gate

Create a bridge plan between src and uros_core before any file movement.
