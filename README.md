# Same Shift, Different Borders

A controlled CIFAR-10 study of **input translation fill**, comparing black, reflection, and held-out replication fill. The convolutional padding inside the CIFAR ResNet-20 stays fixed. The primary comparison is Pair-JS versus Pair-CE: identical paired views and concatenated BatchNorm forward, with and without an established two-view Jensen–Shannon consistency term.

All 12 formal training runs and their final test evaluations are complete. The final protocol was locked to **12 epochs, four groups, and seeds 17/29/43** before any final test access. This reduced local-compute study does not estimate fully converged 60-epoch performance. See `research/protocol.md`, `research/protocol_lock.json`, and `STATUS.md` for current evidence. The final paper is `submission/paper.pdf` (nine pages, author Bing Zhao, no affiliation). Numerical and citation audits are complete; review assurance remains provisional, not a claim of conference acceptance.

Public course repository: [Juniperrrrrrrrr/cifar10-border-consistency](https://github.com/Juniperrrrrrrrr/cifar10-border-consistency).

## Measured results

Three-seed means under the locked 12-epoch budget (all rates in percent):

| Group | Clean | B/R both correct | B/R disagreement | Held-out E | Train seconds/run |
|---|---:|---:|---:|---:|---:|
| Black | 86.20 | 83.87 | 4.64 | 85.19 | 119.44 |
| Reflect | 86.98 | 83.66 | 5.55 | 86.15 | 119.22 |
| Pair-CE | 86.92 | 85.12 | 3.29 | 86.19 | 249.00 |
| Pair-JS | 87.23 | 85.66 | 2.71 | 86.46 | 251.29 |

Pair-JS minus Pair-CE is **+0.54 ± 0.33 percentage points** in both-correct and **−0.58 ± 0.06 points** in disagreement (paired mean ± sample SD over seeds). Both pooled signs hold for all three seeds. Seed 29 loses clean and E accuracy; seed-conditional direction/shift exceptions remain. Same-wrong increases by 0.04 ± 0.31 points on average. These are descriptive results for one short-budget setting. Source: `results/summary.csv`, `group_summary.csv`, `paired_deltas.csv`, `paired_summary.csv` and `CLAIMS_FROM_RESULTS.md`.

Total formal training: 2,216.88 seconds (36.95 minutes) on the local Apple MPS GPU. Each single/paired run processes 540,000/1,080,000 transformed inputs. Maximum observed MPS allocated memory is 783.52/971.10 MiB, including resident data, not an exact hardware peak. All 4,440,000 final test prediction rows are saved in compressed CSVs. The complete run tables and conditional counterexamples accompany the manuscript.

## Environment

Validated on Apple arm64/macOS, Python 3.13.9, PyTorch 2.14.1 and torchvision 0.29.1. The existing Anaconda environment was reused. Exact package versions are in `requirements.txt`; installation into a fresh environment has not yet been tested. CPU is sufficient for the checks and saved-prediction analysis. Training uses the local Apple MPS GPU in float32 and records backend limitations; another device would need a separately registered campaign.

Run from the project root. The `python` below denotes the validated interpreter.

```bash
python scripts/check_environment.py
python scripts/profile_model.py
python tests/reference_check.py
python -m pytest -q tests
```

## Data and locked protocol

CIFAR-10 is public data by Alex Krizhevsky. The official archive is validated against the MD5 built into torchvision. `scripts/download_data.py` uses resumable official range downloads; partial and invalid files are never accepted. The training split is stratified, seed 2026, with 500 validation examples per class. Only the 45,000 training images determine channel moments. The test pickle is not loaded by preparation or training.

```bash
python scripts/download_data.py
python -m src.data
```

`results/provenance/` retains original indices, per-example hashes, split arrays and training moments. Dataset image files are excluded from Git.

## Training

Three-batch smoke and a full training-only pilot are separate from the formal grid. Training logs include CE and JS separately, augmentation summaries, initialization/code identifiers, final checkpoints and cost. All four groups share the original-image order, per-ID flips/shifts and initial state for each seed. Pair-CE and Pair-JS concatenate B/R for one forward. SGD applies the registered weight decay to all parameters. Both paired implementations compute and log raw JS, including coefficient zero in Pair-CE; their timing comparison is for this implementation and does not isolate the overhead of adding JS to an implementation that never computes it.

```bash
python -m src.train --config configs/black-s17.json
python scripts/campaign.py --evaluate
```

A fresh run refuses to overwrite an existing run directory. The campaign skips completed matching runs. To preserve an interrupted attempt and restart it from its original initialization:

```bash
python scripts/campaign.py --evaluate --restart-incomplete
```

Do not edit the locked settings after observing test results. All checkpoints are selected at the registered final epoch. Raw local checkpoints in `runs/` are excluded from Git and can be regenerated; compact run provenance and final predictions are retained with the results.

## Final evaluation and reanalysis

The evaluator requires `locked: true`, an exactly registered checkpoint configuration, and its final epoch. It evaluates 37 inputs per test image: clean plus 12 shifts with B/R/E. E is never used in training or validation. Predictions preserve original image ID, label, shift, fill, group, seed and class.

```bash
python -m src.evaluate --checkpoint runs/black-s17/last.pt --output results/predictions/black-s17.csv.gz --device mps --batch-size 500
python -m src.analyze --predictions results/predictions --output results
python scripts/make_figures.py
python scripts/build_evidence.py --runs-root results/runs
python scripts/posthoc_diagnostics.py
bash scripts/reproduce_fast.sh
```

The three mutually exclusive B/R outcomes are disagreement, both correct, and same wrong; they sum to one. Both-correct is the primary quality metric. Paired treatment differences are Pair-JS minus Pair-CE in percentage points. Sample standard deviations use training seeds, never the twelve dependent shifts as independent replicates. No significance claim is based on pseudo-replication. `results/posthoc_direction_magnitude.csv` is an explicitly post-hoc descriptive check of all 36 seed/shift conditions, rebuilt from saved predictions without inference or selection.

## ARIS and paper

ARIS is pinned to `676f77f0b4bb0d6e76a9188517f550d60fe4b1e6`. Actual skill use and limitations are documented in `research/aris_log.md`. Skill installation is project-local and is excluded from the code release. Source reviews are provisional; no independent external scientific acceptance is claimed.

```bash
bash scripts/setup_aris.sh
bash scripts/setup_template.sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The template is the official CVPR author-kit tag `CVPR2026-v1(latex)` (commit `12909ae437f6dbc7435069cfdb4ca44c18e6a02f`). The manuscript and empirical figures are produced only from real results. Submission details, source revision and public GitHub URL are recorded in `submission/README.md`.

CIFAR information: [official dataset page](https://www.cs.toronto.edu/~kriz/cifar.html). Relevant primary literature and checked bibliography are in `research/related_work.md` and `paper/references.bib`.
