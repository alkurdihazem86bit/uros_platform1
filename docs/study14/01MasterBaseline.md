# 01MasterBaseline.md â€” U-ROS Master Baseline

**Status:** Frozen  
**Baseline Version:** v0.2.0  
**Study 14 Role:** Authoritative baseline anchor

## 1. Purpose

This document defines the validated U-ROS v0.2.0 baseline that all Study 13 bridge work and Study 14 engineering decisions must preserve.

## 2. Baseline Rule

Baseline v0.2.0 is frozen. No Study 14 artifact, retrieval decision, repository refactoring, or future feature may silently modify its validated semantics.

## 3. Protected Baseline Areas

- Validated runtime behavior.
- Existing data and metadata contracts.
- Existing retrieval and processing semantics.
- Existing release and reproducibility evidence.
- Existing tests and validation gates.
- Existing traceability and governance invariants.

## 4. Change Classification

| Class | Meaning |
|---|---|
| Frozen baseline maintenance | Safe correction that preserves validated semantics. |
| Bridge-layer implementation | Study 13/14 integration outside baseline semantics. |
| Future version preparation | Controlled work explicitly targeted to v0.3 or later. |
| Deferred feature | Capability isolated from the baseline until approved. |
| Experimental work | Research activity not eligible for baseline promotion. |

## 5. Study 14 Binding

Study 14 consumes this baseline as an immutable anchor. Its retrieval decision package is governed by `EDR-001-RET-HYBRID`, with v0.3 initially limited to Minimal Hybrid Retrieval:

- Sparse Retrieval.
- Dense Retrieval.
- Basic Hybrid Fusion.
- Basic Reranking.

Advanced retrieval capabilities remain disabled by default and require a future migration decision.

## 6. Integrity Requirements

- Baseline artifacts must remain reproducible.
- Changes must be classified before acceptance.
- Any semantic change requires formal migration approval.
- Verification evidence must be archived.

## 7. Traceability

- Study: Study 14.
- Decision: EDR-001-RET-HYBRID.
- RTM: RTM-RET-01.
- Readiness: 10v0.3Readiness.md.

## 8. Baseline Closure Statement

The v0.2.0 baseline remains the authoritative reference for all subsequent repository, retrieval, validation, and release decisions.
