# Course submission

Author: **Bing Zhao**. No affiliation or student ID is displayed.

1. [Complete English paper](https://github.com/Juniperrrrrrrrr/cifar10-border-consistency/blob/main/submission/paper.pdf): nine pages with all real experimental results, references, and reproduction appendix. Local path: `submission/paper.pdf`.
2. [Independent public code repository](https://github.com/Juniperrrrrrrrr/cifar10-border-consistency).

Reproducible source/paper snapshot: **`4a64549115e48bd33241c8d7c96c3ad3b39b2a98`**. Subsequent commits may update delivery notes without changing this measured source or PDF. Locked training-source commits are recorded per run and compared in `results/source_audit.json`.

Public access was verified without GitHub credentials: repository page, PDF page, and public PDF contents API returned HTTP200. The downloaded API PDF bytes match the local paper. Verification record: `research/publication_verification.json`.

## Real experiment

All 12 formal runs completed: four groups, seeds 17/29/43, 12 epochs per run on the local Apple MPS GPU. The uniform reduction from the requested 60-epoch default was locked before test access; results concern this short-budget setting. Separate smoke and pilot runs are excluded. Formal training totaled 2216.881 seconds (36.95 minutes).

Pair-JS minus Pair-CE, mean±sample SD across paired seeds:

| Metric | Change (percentage points) |
|---|---:|
| Both-correct accuracy | +0.5431 ± 0.3305 |
| Disagreement rate | −0.5783 ± 0.0563 |
| Clean accuracy | +0.3100 ± 0.4158 |
| Replicate-fill accuracy | +0.2742 ± 0.3528 |

Pair-JS clean accuracy is 87.2333%; held-out replicate-fill accuracy is 86.4597%. Seed 29 regresses on clean and E, and conditional counterexamples remain in the paper. No statistical-significance or universal-robustness claim is made.

All 4,440,000 final evaluation rows are retained as compressed predictions; all 12 compact run records and split provenance are included. Dataset image originals and raw local checkpoints are excluded. Checkpoints can be regenerated from the registered configurations.

## Reproduction

From the project root in the validated Python environment:

```bash
bash scripts/reproduce_fast.sh
python scripts/build_evidence.py --runs-root results/runs
(cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex)
```

The exact snapshot above was independently extracted with `git archive`, without dataset images, local training runs or a local ARIS installation. CPU reference/tests, all nine metric/cost tables, compact-record evidence generation and PDF compilation passed; corrected decimal displays reproduce identically. See `research/final_snapshot_reproduction.json`.

Numerical audit: PASS for 300 claim/cell records. Citation audit: 13 cited entries/16 uses, all KEEP after actual fresh per-entry checks. All nine PDF pages were rendered and inspected, including the requested reduced whitespace. Native semantic review remains provisional; no conference acceptance or independently verified runtime model identity is claimed.

The author should understand the input-fill intervention, why Pair-CE controls doubled inputs, and why agreement can still be wrong; explanations are in `research/author_notes.md`. Confirm the course's final submission format before handing in the PDF and repository URL.
