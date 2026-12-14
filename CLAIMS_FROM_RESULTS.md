# Claims from results — fresh ARIS result-to-claim review

**Verdict: yes, for the bounded descriptive aggregate claim.** In the locked 12-epoch CIFAR-10 ResNet-20 campaign, Pair-JS has higher B/R both-correct accuracy and lower B/R hard-label disagreement than matched Pair-CE, averaged over the three registered training seeds. Both pooled signs hold in each seed. This does not establish statistical significance, uniform improvement in every condition, or general robustness.

**Semantic acceptance: provisional.** The native reviewer configuration is `gpt-6-astra` / `ultra`; actual runtime identity is unknown. The review is same-family under the configured route, not cross-family certified. Confidence is high for the checked arithmetic and this narrowly scoped interpretation.

## Primary result-to-claim check

All differences are Pair-JS minus Pair-CE, in percentage points. SD is sample SD across three training seeds, not across shifted image instances.

| Metric | Mean change ± sample SD | Seeds with favorable sign |
|---|---:|---:|
| B/R both-correct accuracy | +0.543056 ± 0.330457 | 3/3 |
| B/R disagreement | -0.578333 ± 0.056347 | 3/3 |
| B/R same-wrong | +0.035278 ± 0.305521 | 2/3 |
| Clean accuracy | +0.310000 ± 0.415812 | 2/3 |
| Black-fill accuracy | +0.273889 ± 0.288394 | 2/3 |
| Reflect-fill accuracy | +0.352778 ± 0.370306 | 2/3 |
| Replicate-fill accuracy (E) | +0.274167 ± 0.352847 | 2/3 |

Pair-CE and Pair-JS mean both-correct are 85.118611% and 85.661667%; mean disagreement is 3.285000% and 2.706667%. Matched Pair-CE is the appropriate JS control: the independently inspected compact records match initialization, all augmentation records, normalization, 12 epochs, 540,000 original-image exposures and 1,080,000 transformed inputs. Black and Reflect are descriptive training-strategy references, with half as many transformed inputs; their differences do not isolate JS. Pair-CE also computes raw JS and multiplies it by zero, so the observed Pair-JS/Pair-CE runtime ratio compares the actual implemented paths. It does not measure marginal JS overhead relative to an optimized pure-CE implementation that omits JS computation.

The positive both-correct change means the pooled result is more than prediction convergence alone. However, same-wrong rises slightly on average. The partition is exact: the changes in both-correct, disagreement and same-wrong sum to zero. This describes net outcome frequencies, not a claim that particular examples moved from disagreement to correct agreement.

Source: `results/summary.csv`, `results/paired_deltas.csv`, `results/paired_summary.csv`, `results/group_summary.csv`; independently rebuilt from all `results/predictions/*.csv.gz`.

## Seed and preregistered marginal checks

| Seed | Both-correct | Disagreement | Same-wrong | Clean | E |
|---|---:|---:|---:|---:|---:|
| 17 | +0.744167 | -0.548333 | -0.195833 | +0.540000 | +0.520833 |
| 29 | +0.161667 | -0.543333 | +0.381667 | -0.170000 | -0.130000 |
| 43 | +0.723333 | -0.643333 | -0.080000 | +0.560000 | +0.431667 |

Seed 29 also decreases B accuracy by 0.055833 pp and R accuracy by 0.070833 pp. Thus clean/B/R/E improvements are mean-only results, and E transfer is mixed across seeds.

| Marginal condition | Both-correct mean ± SD | Disagreement mean ± SD | E mean ± SD |
|---|---:|---:|---:|
| magnitude = 1 | +0.452500 ± 0.316633 | -0.450833 ± 0.074218 | +0.277500 ± 0.409428 |
| magnitude = 2 | +0.478333 ± 0.348679 | -0.468333 ± 0.077513 | +0.200000 ± 0.383316 |
| magnitude = 4 | +0.698333 ± 0.338437 | -0.815833 ± 0.120968 | +0.345000 ± 0.280635 |
| direction = down | +0.623333 ± 0.310501 | -0.554444 ± 0.226895 | +0.316667 ± 0.460953 |
| direction = left | +0.446667 ± 0.295541 | -0.397778 ± 0.150308 | +0.367778 ± 0.258378 |
| direction = right | +0.645556 ± 0.296542 | -0.736667 ± 0.018559 | +0.275556 ± 0.293491 |
| direction = up | +0.456667 ± 0.429431 | -0.624444 ± 0.073510 | +0.136667 ± 0.433218 |

There is no reversal in the three-seed marginal means of either primary metric. Both primary metrics improve in every seed-by-magnitude marginal. A seed-by-direction exception remains: **seed 29/up has both-correct −0.036667 pp, disagreement −0.686667 pp and same-wrong +0.723333 pp**. In that direction, lower disagreement accompanies lower joint correctness. Seed 29 E falls at magnitudes 1 and 2 (−0.195000 and −0.242500 pp) and for down/right/up (−0.170000/−0.063333/−0.360000 pp). E rises for seed 29 at magnitude 4 and left direction, so its conditional behavior is mixed.

Source: `results/by_magnitude.csv`, `results/by_direction.csv`, `results/paired_by_magnitude.csv`, `results/paired_by_direction.csv`. These conditions share images and are descriptive, not independent replication.

## Post-hoc direction × magnitude check

This additional check is **post-hoc and descriptive**. It uses the already saved predictions; it does not select models, hyperparameters, epochs, checkpoints, seeds or cases, and does not change the locked primary protocol or preregistered case selection. The full unfiltered result is `results/posthoc_direction_magnitude.csv`: all 3 seeds × 12 conditions (36 rows), each with 10,000 B/R pairs per run. Rebuild this entire table with `/opt/anaconda3/bin/python scripts/posthoc_diagnostics.py`; the script reads only the saved six Pair-CE/Pair-JS prediction files and performs no inference or tuning. The following table lists every condition with an adverse primary-metric sign; the full file also includes every favorable condition.

| Seed | Magnitude | Direction | Both-correct change | Disagreement change | Same-wrong change |
|---|---:|---|---:|---:|---:|
| 29 | 1 | left | -0.140000 | +0.400000 | -0.260000 |
| 29 | 2 | down | -0.020000 | -0.180000 | +0.200000 |
| 29 | 2 | up | -0.290000 | -0.320000 | +0.610000 |

Seed 29/left/1 worsens both primary metrics. Seed 29/down/2 and seed 29/up/2 reduce both-correct despite reduced disagreement. Across seeds, all twelve joint-condition means still have higher both-correct and lower disagreement. These finer exceptions rule out uniform dominance; they do not reverse the bounded pooled conclusion.

## Claims supported, unsupported, and missing evidence

Candidate interpretation I01 in `research/claims_evidence.csv` is supported as written: a joint improvement in the two reported mean metrics in this short-budget setting, without significance or universality. All 32 numeric candidate estimates/SDs reproduce within export rounding; numerical consistency alone does not authorize broader wording.

A suitable bounded claim is: “In the locked 12-epoch CIFAR-10 ResNet-20 campaign with three matched training seeds, adding JS to two-view CE increased mean B/R both-correct accuracy by 0.54 pp and reduced mean B/R disagreement by 0.58 pp, with both pooled directions present in all three seeds; conditional failures remain.” This is review guidance only; no paper prose was edited by this reviewer.

The evidence does not support uniform per-seed/per-condition gains, universal invariance, a statistically established improvement, 60-epoch converged performance, other datasets/backbones, natural camera motions, all unseen fills, calibration, SOTA, or novelty. Three seeds and a shared test set leave effect precision and external validity unresolved. E is one specific unseen fill, not a broad out-of-distribution benchmark. The shared-displacement experiment does not attribute the entire clean-to-shift gap to border pixels.

No further experiment is necessary to report the bounded descriptive observation. Preserve the locked campaign and its negative cases. Do not adjust lambda, epochs, checkpoints, seeds or case criteria in response to these test results. Any broader study would require a separate prospective protocol.

## Evidence-precheck and integrity check

The initial `research/evidence_precheck_initial.json` has seven `value_not_found` results. Inspection of the installed helper confirms that its conservative numeric-token matcher excludes a preceding comma from safe boundaries. Direct CSV parsing and independent recomputation resolve all seven flags: the cited numeric values exist and match the predictions. The subsequent `research/evidence_precheck.json` verifies seven complete CSV rows by substring existence only. Neither precheck proves arithmetic or semantic support.

This reviewer independently reconstructed all 4,440,000 saved prediction rows across 12 runs without importing the project's evaluation or analysis functions. The complete 37-input image grids, 120,000 B/R pairs per model, label matching, prediction checksums, exhaustive outcome partitions, all eight metric CSV tables and 32 numeric claim entries were checked. Rate-table differences from the independent reconstruction are at most 4.45 × 10⁻⁹ in the exported percentage/percentage-point units. Full results, source hashes and checks are in `research/result_to_claim_review.json`. No training or inference was rerun.

`results/run_audit.json` reports a passed locked-run/numerical audit. `results/source_audit.json` documents scientific training-source identity across recorded commits; that git comparison was not rerun in this claim review. The specific `EXPERIMENT_AUDIT.json` artifact was absent when inspected, so the skill's formal `integrity_status` is `unavailable`, while the narrower numerical and matched-record checks above passed. This review does not claim a completed cross-family experiment-integrity or semantic certification.

## Review provenance and routing

The parent task and `research/result_reviewer_route.json` record native `gpt-6-astra` / `ultra` configuration, with a fresh review context. No backend-reported actual runtime model is available; it remains null/unknown. `review_independence: same-family`; `acceptance_status: provisional`; `independence_verified: false`; `cross_family_certification: false`. The positive gate concerns only the bounded aggregate statement.

Route: confirm the bounded descriptive claim and retain the documented conditional counterexamples. No experiments, paper prose, narrative report, or preregistered case-selection rules were changed by this reviewer. The caller owns downstream trace/log integration.
