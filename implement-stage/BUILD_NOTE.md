# Build note

| Rung | Feature | Acceptance | Tier | Status |
|---|---|---|---|---|
| F0 | Independent CPU reference | python tests/reference_check.py | MUST | passed |
| F1 | Paired PyTorch transform, loss and network | python -m pytest tests/test_core.py | MUST | pending |
| F2 | Train-only split and runnable training pilot | python -m src.train --config configs/pilot.json | MUST | pending |
| F3 | Final training and prediction artifacts | full campaign after lock | MUST | pending |
| F4 | Recomputed metrics and paper | analysis, clean replay, compile and render | MUST | pending |

## Run record
2026-12-14: `/opt/anaconda3/bin/python tests/reference_check.py`, exit 0, Reference checks passed. No stubs remain in that reference.

## Deferred
GitHub publication awaits a specific authorized independent remote, as required by brief.

## Blockers
None identified yet. Local MPS available outside sandbox.
