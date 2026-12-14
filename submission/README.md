# Course submission

Paper author: **Bing Zhao**. No affiliation or student ID is shown, following the author's latest instruction.

- PDF: `submission/paper.pdf`, containing the complete real experiment (currently nine pages; final claim/citation checks in progress).
- Independent GitHub URL: **not specified / not published**. The task brief requires a specific authorized remote before publication. Instructor access cannot be verified until that remote exists.
- Locked training source revision: `0f072d09bf9fbddbea389cf251c75d83a148ca8d`.
- Later recorded revision: `dc1562575f59737557eacf736a445bd4c0a3720b`; scientific training files match the locked revision, verified in `results/source_audit.json`.
- Final source/evidence snapshot commit: to be recorded after final audit.

All 12 formal training runs, four groups by seeds 17/29/43, completed 12 epochs on the local Apple MPS GPU. The budget was uniformly shortened before test access. Formal training cost is 2216.881s (36.95min). All 12 final models were tested on 370,000 inputs each, with saved predictions.

Pair-JS minus Pair-CE (mean±sample SD across paired seeds): both-correct +0.5431±0.3305pp; disagreement -0.5783±0.0563pp. Pair-JS clean 87.2333% and held-out replicate-fill 86.4597%; seed 29 regresses on clean and E, and conditional counterexamples are retained. These are descriptive short-budget observations, not statistical significance or universal robustness.

From the project root in the validated Python environment:

```bash
bash scripts/reproduce_fast.sh
python scripts/build_evidence.py --runs-root results/runs
(cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex)
```

Dataset images and local checkpoints are excluded from the code release. Compressed predictions, split indices/hashes and compact run metadata/logs are included, so metric tables and costs can be rebuilt without retraining. Training/evaluation and public-image figure reconstruction commands are in `README.md`. Publication and teacher access remain outstanding until an independent remote is explicitly authorized.
