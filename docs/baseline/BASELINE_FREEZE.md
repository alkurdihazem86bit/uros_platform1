# U-ROS Engineering Baseline Freeze

## Status
This document freezes the validated engineering baseline for the current U-ROS phase.

## Frozen Invariants
- Python Unicode objects are valid.
- SearchResponse serialization is valid.
- Pydantic model_dump is valid.
- Pydantic model_dump_json is valid.
- FastAPI serialization is valid.
- Generator is available and operational.
- Router is available and operational.
- Retriever is available and operational.
- Streamlit rendering is valid.

## Non-Negotiable Rules
- Do not reopen frozen layers without a documented Change Event.
- Do not modify main.py for the closed Unicode boundary.
- Do not confuse fallback page attribution with true source page attribution.
- Do not interpret diagnostic traces as production logic.

## Change Event Requirement
A change event must include:
- Description of the changed artifact.
- Reason for reopening.
- Owner approval.
- Verification plan.
- Rollback plan.
