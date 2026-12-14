# Course submission status

The requested final deliverables are an English experimental paper PDF and a teacher-accessible independent GitHub repository URL.

Current state: the local four-group, three-seed, 12-epoch campaign is running under a protocol locked before final test access. No complete-results PDF or repository URL is claimed yet.

- Final PDF target: `submission/paper.pdf` (created only after real results and page inspection).
- Independent GitHub URL: **not specified / not published**. The task brief requires a concrete authorized remote before publication.
- Training source revision: `0f072d09bf9fbddbea389cf251c75d83a148ca8d`.
- Full local recovery: from project root, in the validated Python environment, `python scripts/campaign.py --evaluate --restart-incomplete`.
- CPU check: `python tests/reference_check.py` and `python -m pytest -q tests`.

Check `STATUS.md` for the latest verified completion counts. Dataset images and checkpoints are excluded from the code repository. Final prediction CSVs and compact run provenance will allow rebuilding tables without retraining. Access for the instructor remains unverified until an authorized hosted URL exists.
