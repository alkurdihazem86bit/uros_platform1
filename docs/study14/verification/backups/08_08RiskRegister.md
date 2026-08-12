# 08RiskRegister.md â€” Study 14 Risk Register

**Status:** Official  
**Study:** Study 14  
**Baseline:** v0.2.0 Frozen

## Risk Register

| ID | Risk | Likelihood | Impact | Mitigation | Rollback | Version |
|---|---|---|---|---|---|---|
| R-001 | Frozen baseline drift | Medium | Very High | Manifest, checksum, regression gates | Restore validated v0.2.0 | All |
| R-002 | Traceability loss | Medium | High | Bidirectional RTM and ID scans | Rebuild RTM links | All |
| R-003 | Repository contamination | Medium | High | Separate docs/src/tests/planning paths | Remove contaminated artifacts | All |
| R-004 | Path confusion | High | Medium | Explicit path assertions | Restore canonical layout | Study 14 |
| R-005 | Encoding failure | High | High | UTF-8/UTF-8-SIG validation | Restore valid artifact | All |
| R-006 | Circular dependency | Medium | High | Directional graph and review | Refactor bridge edges | v0.3 |
| R-007 | Schema instability | Medium | High | Versioned canonical schemas | Restore prior schema | v0.3 |
| R-008 | Retrieval regression | Medium | High | Benchmark and regression gates | Restore validated retrieval | v0.3 |
| R-009 | Arabic normalization failure | Medium | High | Language-specific tests and review | Disable affected path | v0.3 |
| R-010 | Premature feature expansion | Medium | High | Feature flags OFF and roadmap control | Defer feature | v0.3 |
| R-011 | Benchmark drift | Medium | Medium | Version datasets and metric definitions | Restore prior benchmark | All |
| R-012 | Release provenance loss | Low | Very High | Manifest, checksum, and audit evidence | Withdraw release candidate | Release |

## Governance Rule

Any high-impact risk without an accepted mitigation blocks promotion.
