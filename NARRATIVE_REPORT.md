# Evidence narrative

This file is generated only after the complete locked campaign passes the deterministic audit. It collects descriptive evidence; it does not substitute for the ARIS secondary-agent semantic claim review.

## Scope and completed runs

All 12 formal runs completed: four training groups × seeds 17, 29, and 43, each trained for 12 epochs on 45,000 CIFAR-10 images. The requested 60-epoch default was uniformly reduced before test access using the training-only timing pilot. Last-epoch checkpoints were evaluated; these are short-budget exploratory results, not converged 60-epoch benchmarks.

Every model used the same 10,000 official test images, clean plus 12 shifts × three fills: 370,000 inputs and 120,000 B/R pairs per model. Within a seed, all four groups share initialization and all 12 augmentation summaries. Source: `results/run_audit.json`, `research/protocol_lock.json`, and the compact run records in `results/runs/`.

## Primary paired comparison

All deltas below are Pair-JS minus Pair-CE in percentage points (pp), mean ± sample standard deviation over the three training seeds. The 12 shifts of one image are not treated as independent observations.

| Metric | Paired change (pp) | Positive-seed changes / 3 |
|---|---:|---:|
| Clean accuracy | +0.31 ± 0.42 | 2 |
| Both-correct accuracy | +0.54 ± 0.33 | 3 |
| Disagreement rate | -0.58 ± 0.06 | 0 |
| Same-wrong rate | +0.04 ± 0.31 | 1 |
| Black-fill accuracy | +0.27 ± 0.29 | 2 |
| Reflect-fill accuracy | +0.35 ± 0.37 | 2 |
| Replicate-fill accuracy | +0.27 ± 0.35 | 2 |

Both-correct accuracy increased and disagreement decreased on average in this short-budget setting. This is a joint improvement in the two reported mean metrics; it is not evidence of statistical significance or universal invariance.

Source: `results/paired_summary.csv` (metric rows), `results/paired_deltas.csv` (seeds), and `results/summary.csv` (run-level metrics).

## Four-group results

All rates are percentages, mean ± sample SD over seeds.

| Group | Clean | Both correct | Disagreement | Same wrong | B | R | E (unseen fill) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Black | 86.20 ± 0.37 | 83.87 ± 0.37 | 4.64 ± 0.23 | 11.49 ± 0.26 | 86.16 ± 0.30 | 85.27 ± 0.35 | 85.19 ± 0.32 |
| Reflect | 86.98 ± 0.08 | 83.66 ± 0.13 | 5.55 ± 0.22 | 10.78 ± 0.09 | 85.39 ± 0.11 | 86.34 ± 0.07 | 86.14 ± 0.16 |
| Pair-CE | 86.92 ± 0.18 | 85.12 ± 0.13 | 3.29 ± 0.06 | 11.60 ± 0.09 | 86.53 ± 0.10 | 86.28 ± 0.13 | 86.19 ± 0.19 |
| Pair-JS | 87.23 ± 0.25 | 85.66 ± 0.21 | 2.71 ± 0.01 | 11.63 ± 0.22 | 86.81 ± 0.19 | 86.63 ± 0.25 | 86.46 ± 0.19 |

Source: `results/group_summary.csv` and `results/summary.csv`; paper Tables 1 and 2. E is replicate padding and was absent from training. Changes in clean accuracy and E accuracy are reported separately; lower disagreement alone does not establish improved correctness.

## Per-seed primary outcomes

| Seed | Both-correct change (pp) | Disagreement change (pp) | Clean change (pp) | E change (pp) |
|---|---:|---:|---:|---:|
| 17 | +0.744 | -0.548 | +0.540 | +0.521 |
| 29 | +0.162 | -0.543 | -0.170 | -0.130 |
| 43 | +0.723 | -0.643 | +0.560 | +0.432 |

## Complete per-run results

Each row is one registered formal run, with rates in percent. All 12 rows below come directly from `results/summary.csv`; no across-seed averaging is applied. The unique run ID identifies its compact logs in `results/runs/<run_id>/`. Paper Table `tab:per-run-results` contains the same metrics, runtime, and observed-memory values.

| Run ID | Group | Seed | Clean | Both correct | Disagreement | Same wrong | B | R | E | Train (s) | Observed MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| black-s17 | Black | 17 | 85.96 | 83.66 | 4.89 | 11.45 | 86.13 | 85.12 | 85.05 | 111.29 | 783.52 |
| reflect-s17 | Reflect | 17 | 87.05 | 83.52 | 5.80 | 10.68 | 85.26 | 86.42 | 86.24 | 115.46 | 783.52 |
| pair-ce-s17 | Pair-CE | 17 | 86.87 | 85.08 | 3.26 | 11.66 | 86.46 | 86.23 | 86.12 | 253.61 | 971.10 |
| pair-js-s17 | Pair-JS | 17 | 87.41 | 85.82 | 2.71 | 11.46 | 86.94 | 86.84 | 86.64 | 245.26 | 971.10 |
| black-s29 | Black | 29 | 86.01 | 83.66 | 4.58 | 11.77 | 85.88 | 85.02 | 84.97 | 118.34 | 783.52 |
| reflect-s29 | Reflect | 29 | 86.98 | 83.75 | 5.41 | 10.84 | 85.45 | 86.29 | 86.23 | 119.68 | 783.52 |
| pair-ce-s29 | Pair-CE | 29 | 87.12 | 85.27 | 3.24 | 11.49 | 86.65 | 86.43 | 86.40 | 244.02 | 971.10 |
| pair-js-s29 | Pair-JS | 29 | 86.95 | 85.43 | 2.70 | 11.88 | 86.59 | 86.36 | 86.27 | 261.07 | 971.10 |
| black-s43 | Black | 43 | 86.62 | 84.30 | 4.46 | 11.24 | 86.48 | 85.67 | 85.56 | 128.69 | 783.52 |
| reflect-s43 | Reflect | 43 | 86.90 | 83.72 | 5.45 | 10.83 | 85.45 | 86.31 | 85.97 | 122.53 | 783.52 |
| pair-ce-s43 | Pair-CE | 43 | 86.78 | 85.01 | 3.35 | 11.63 | 86.49 | 86.18 | 86.04 | 249.37 | 971.10 |
| pair-js-s43 | Pair-JS | 43 | 87.34 | 85.74 | 2.71 | 11.55 | 86.89 | 86.70 | 86.47 | 247.55 | 971.10 |

Source: `results/summary.csv`, selected by `run_id`; audit: `results/run_audit.json`. Runtime and memory definitions match the training-cost section below.

## Shift-magnitude analysis

| Magnitude | Both-correct change (pp) | Disagreement change (pp) | E change (pp) |
|---|---:|---:|---:|
| 1 | +0.45 ± 0.32 | -0.45 ± 0.07 | +0.28 ± 0.41 |
| 2 | +0.48 ± 0.35 | -0.47 ± 0.08 | +0.20 ± 0.38 |
| 4 | +0.70 ± 0.34 | -0.82 ± 0.12 | +0.35 ± 0.28 |

Opposite-sign conditional means relative to the pooled mean: none for the two primary metrics.
This statement concerns conditional means pooled across the three training seeds. It does not assert that every individual seed improves in every condition.
Source: `results/by_magnitude.csv`, matched by seed and magnitude; Figure 2 uses magnitude means and sample SD over seeds. These are descriptive conditional analyses.

### Individual-seed conditional counterexamples

Scope: individual training seeds, separate from the across-seed conditional means above. Every seed/condition with a negative both-correct change or a positive disagreement change is listed below; all changes are Pair-JS minus Pair-CE in percentage points. Same-wrong changes are retained to distinguish agreement from correctness. These are fixed-condition descriptive results, not newly selected experiments.
No individual seed/condition has both-correct change < 0 or disagreement change > 0.

## Direction analysis

| Direction | Both-correct change (pp) | Disagreement change (pp) | E change (pp) |
|---|---:|---:|---:|
| down | +0.62 ± 0.31 | -0.55 ± 0.23 | +0.32 ± 0.46 |
| left | +0.45 ± 0.30 | -0.40 ± 0.15 | +0.37 ± 0.26 |
| right | +0.65 ± 0.30 | -0.74 ± 0.02 | +0.28 ± 0.29 |
| up | +0.46 ± 0.43 | -0.62 ± 0.07 | +0.14 ± 0.43 |

Opposite-sign conditional means relative to the pooled mean: none for the two primary metrics.
This statement concerns conditional means pooled across the three training seeds. It does not assert that every individual seed improves in every condition.
Source: `results/by_direction.csv`, matched by seed and direction; Figure 2 uses magnitude means and sample SD over seeds. These are descriptive conditional analyses.

### Individual-seed conditional counterexamples

Scope: individual training seeds, separate from the across-seed conditional means above. Every seed/condition with a negative both-correct change or a positive disagreement change is listed below; all changes are Pair-JS minus Pair-CE in percentage points. Same-wrong changes are retained to distinguish agreement from correctness. These are fixed-condition descriptive results, not newly selected experiments.

| Seed | Direction | Both-correct change (pp) | Disagreement change (pp) | Same-wrong change (pp) |
|---:|---|---:|---:|---:|
| 29 | up | -0.0366667 | -0.6866667 | +0.7233333 |

Source selector: `results/by_direction.csv` with `seed=29; direction=up; group=Pair-CE,Pair-JS`; paired runs `pair-ce-s29` and `pair-js-s29`.

## Training cost

Training time excludes data loading, preloading, and initialization; it includes logging and checkpoint writes. MPS memory is the maximum observed allocated bytes sampled after forward/backward and includes resident training data. It is not an exact hardware or allocator peak.

| Group | Total time per run (s) | Epoch time (s) | Observed allocated MiB | Originals per run | Transformed inputs per run |
|---|---:|---:|---:|---:|---:|
| Black | 119.44 ± 8.75 | 9.92 ± 0.73 | 783.52 ± 0.00 | 540,000 | 540,000 |
| Reflect | 119.22 ± 3.56 | 9.90 ± 0.30 | 783.52 ± 0.00 | 540,000 | 540,000 |
| Pair-CE | 249.00 ± 4.81 | 20.71 ± 0.40 | 971.10 ± 0.00 | 540,000 | 1,080,000 |
| Pair-JS | 251.29 ± 8.54 | 20.90 ± 0.71 | 971.10 ± 0.00 | 540,000 | 1,080,000 |

Total formal training time: 2216.88 s (0.616 hours). Pair-JS / Pair-CE mean runtime ratio: 1.009. Single-input reference groups process half as many transformed inputs per epoch, so differences from those groups do not isolate the JS term.

Source: `results/summary.csv` and `results/runs/<run_id>/{metadata.json,epochs.csv,config.json,augmentations.json}`.

## Claims and limitations

The measured differences concern input-fill sensitivity conditional on identical displacement, flipping, and retained pixels. They do not attribute the entire clean-to-shift accuracy gap to border pixels. This study uses one dataset, one small backbone, artificial shifts, only three seeds, and a uniformly shortened 12-epoch budget. Backend nondeterminism may remain on MPS. No statistical-significance claim, first-method claim, or universal-robustness claim follows from these tables.

Figure 1 uses the registered test image and real transformed pixels. Figure 3 uses registered seed-17 selection conditions and may show both successes and failures. Selection provenance is `results/figures_provenance.json` and `results/cases.csv`; their existence is checked by the separate figure-generation step.

Candidate statements and exact CSV selectors are recorded in `research/claims_evidence.csv`. Numerical consistency passed; independent semantic review is a separate, explicitly recorded ARIS step.
