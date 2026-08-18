# Engineering Decision Log

## DEC-001
Decision: Freeze validated Unicode and serialization boundaries.
Evidence: repr/model_dump/model_dump_json traces passed.
Reason: Prevent repeated invalid debugging cycles.
Impact: Stabilizes project governance.
Status: Approved

## DEC-002
Decision: Treat current API layer as closed for this issue.
Evidence: API boundary validated.
Reason: No further main.py modification is justified.
Impact: Enables progression to cleanup and regression protection.
Status: Approved
