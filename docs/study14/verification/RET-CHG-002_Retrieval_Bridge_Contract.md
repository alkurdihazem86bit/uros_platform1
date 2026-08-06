# RET-CHG-002 — Retrieval Bridge Contract

Date: 2026-08-06
Branch: study14-repository-refactoring
Baseline: 77dfa92
Status: Draft for review

## Objective

Define a stable canonical retrieval contract between the src v0.3 stack and the active isolated uros_core stack.

## Scope

- src/retrieval/retriever.py
- src/retrieval/vector_store.py
- uros_core/retriever.py
- uros_core/hybrid_search/hybrid_retriever.py
- tests/retrieval/

## Query Contract

- query: str
- retrieve_k: int
- where: optional dict
- force_global: bool

## Candidate Contract

Each candidate must preserve:

- text: str
- metadata: dict
- distance: float or null
- score: float or null
- rerank_score: float or null

## Semantic Rules

- distance preserves the original vector-store distance.
- score is a derived ranking value and must not replace distance.
- rerank_score is produced only by a reranking component.
- metadata must not be discarded during adaptation.
- candidate ordering must be explicit and testable.
- empty results must return a valid empty response.

## Response Contract

The canonical bridge response contains:

- candidates: list
- timings: optional dict
- fallback_used: bool
- source: canonical or legacy

## Current Implementations

### src/retrieval/retriever.py

- Collection query integration.
- Optional ONNX reranking.
- Filter fallback behavior.
- Returns texts, metadata, and distances.

### src/retrieval/vector_store.py

- Chroma ownership.
- Intent-aware filtering.
- Structural garbage filtering.
- Derived score ordering.
- Returns texts, metadata, and derived distances.

### uros_core/retriever.py

- Legacy active retrieval implementation.
- Corpus and BM25-related behavior.
- Domain-specific result handling.

### uros_core/hybrid_search/hybrid_retriever.py

- Legacy dense plus sparse retrieval.
- BM25 and Chroma integration.
- Independent runtime configuration.

## Restrictions

- No file movement.
- No deletion.
- No uros_core merge.
- No benchmark_runner.py changes.
- No Chroma migration.
- No BM25 optimization.
- No adapter implementation before contract tests pass.

## Acceptance Gate

- Contract differences documented.
- Characterization tests added.
- Existing suite remains 23/23 PASS.
- Adapter behavior is isolated and reversible.
- v0.2.0 remains unchanged.

## Implementation Difference Matrix

| Implementation | Input | Output | Filtering | Reranking | Sparse Retrieval |
|---|---|---|---|---|---|
| src/retrieval/retriever.py | collection, query, optional where | texts, metadata, distances | Chroma where + fallback | Optional ONNX | No |
| src/retrieval/vector_store.py | query, retrieve_k | texts, metadata, derived distances | Intent and structural filtering | No | No |
| uros_core/retriever.py | collection, corpus, metadata | legacy retrieval result | Domain-specific behavior | Available in legacy path | BM25-related |
| uros_core/hybrid_search/hybrid_retriever.py | query, top_k | hybrid result dictionary | Legacy implementation | No dedicated reranker | BM25 + dense |

## Contract Gaps

- The two src components use the same candidate method name with different semantics.
- retrieve_k is not applied identically across implementations.
- distance and derived score are not represented consistently.
- fallback behavior differs between implementations.
- legacy result objects are not yet normalized to the canonical candidate shape.
- current tests do not fully cover cross-stack contract equivalence.

## Bridge Decision

The bridge must normalize outputs without changing retrieval algorithms.

The bridge must:

- preserve original text;
- preserve metadata;
- preserve raw distance when available;
- expose derived score separately;
- expose rerank_score separately;
- mark whether fallback was used;
- identify the source implementation;
- return an empty valid response for empty retrieval.

The bridge must not:

- merge src and uros_core implementations;
- modify Chroma configuration;
- modify BM25 behavior;
- silently convert distance into score;
- discard legacy metadata.
