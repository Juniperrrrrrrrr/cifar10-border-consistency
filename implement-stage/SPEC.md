# Implementation specification

Base commit: none (new independent project, not yet a Git repository).

Build a reproducible CIFAR-10 experiment with paired black/reflect input translation, a CIFAR ResNet-20, stable differentiable Jensen–Shannon regularization, fixed per-example augmentations, train-only normalization, and saved predictions. The user-supplied task brief defines scientific requirements. Inputs are only the brief and public CIFAR-10. Outputs include split manifests, logs, final checkpoints, compressed prediction rows, re-computable metrics, figures, and an English paper when real results exist. The CPU reference check must pass first. Formal test evaluation requires a locked protocol. Publication is deferred until a specific authorized independent remote exists. No invented numeric results or review outcomes.

Success commands: `python tests/reference_check.py`; `python -m pytest tests`; actual training followed by prediction-based summary; LaTeX build and rendered-page inspection.
