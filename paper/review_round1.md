# Independent paper review — Round 1

## Review identity and scope

- Configured reviewer: `gpt-6-astra`, effort `xhigh`, as supplied by the host spawn. Runtime-returned model identity is unavailable; this is configuration provenance, not verified runtime identity.
- Fresh review: no previous review, improvement log, executor fix list, or result-review verdict was used as evidence.
- Purpose: a course empirical report using CVPR 2026 formatting. This score is not a prediction or certification of conference acceptance. Semantic acceptance remains **provisional**; no cross-family certification is asserted.
- Reviewed snapshot: the ten-page `paper/main.pdf` whose PDF metadata records creation at 2026-12-14 16:45:08 CST, and its `tmp/paper-render/page-01.png` through `page-10.png` renders. Every page was opened with `view_image`. A fresh grayscale rendering of page 5 was also generated from the actual PDF and inspected.
- Source read: `main.tex`, every included section including Appendix A, `generated_results.tex`, `math_commands.tex`, `figures/latex_includes.tex`, and the bibliography. Checked the actual protocol/lock, per-run and paired CSVs, magnitude/direction and post-hoc CSVs, selected-case CSV, and relevant training/model/loss code. Independently recomputed group means/SDs, conditional means/SDs, and training-time sum from CSVs. This review did not retrain or reconstruct all raw predictions.
- During review, the host relayed a new user request for author **Bing Zhao**, no affiliation, and less blank space. The host is revising those items separately. Layout findings below describe the explicitly identified old PDF, not an uninspected replacement. The old author string is not treated as a defect in this review.

## Overall score

**OverallScore: 7/10. Course-submission readiness: Almost.**

The empirical comparison is complete and carefully calibrated for the stated short-budget purpose. The remaining issues are mainly a conspicuous layout problem, standalone figure/table interpretation, and avoidable writing friction. No critical scientific contradiction or unsupported headline improvement was found. These recommendations can be implemented without further experiments or test-driven tuning.

## Summary

The paper measures whether adding two-view Jensen–Shannon consistency to matched black/reflection supervision improves both-correct accuracy, while distinguishing that improvement from agreement on wrong labels. Three matched CIFAR-10 ResNet-20 seeds support a pooled increase of 0.54 ± 0.33 percentage points in both-correct accuracy and a change of −0.58 ± 0.06 points in disagreement under the locked 12-epoch budget. The paper preserves the slight average increase in same-wrong outcomes, seed-29 accuracy regressions, and finer conditional failures, so the interpretation remains an aggregate descriptive result rather than a general robustness claim.

## Ranked strengths

1. **The primary control addresses the real confound.** Pair-CE and Pair-JS share both supervised views, initialization, image order, sampled augmentations, and a concatenated batch-normalization forward. Single-fill models are clearly identified as different training strategies with different input counts. The code inspected matches this explanation.
2. **Agreement is evaluated with correctness.** The C/D/W partition is correct and exhaustive. The manuscript explains that disagreement includes both one-correct pairs and differently wrong pairs, and it does not mistake a net frequency identity for example-level transitions.
3. **The adverse observations remain visible.** Tables retain all seeds, same-wrong increases, and clean/E regressions. The direction and post-hoc condition examples are numerically supported. The registered case selection is transparent even when it yields duplicate images and overlapping categories.
4. **Reporting units and experimental scope are unusually clear for a course report.** SDs use training seeds, not translated instances. The fixed final checkpoint, reduced training budget, absence of E from training, and limits of timing/memory observations are specified. No statistical-significance claim is made.
5. **The report is substantially self-contained at the method level.** Fill semantics, normalization order, architecture, optimizer, loss normalization, test grid, dataset split, and retained evidence locations are supplied. The distinction between input fill and internal convolution padding is maintained.

## Ranked weaknesses and concrete fixes

### MAJOR 1 — Old-PDF float placement interrupts the ending and creates conspicuous blank regions

**Evidence:** In the inspected snapshot, Section 6 begins at the bottom of page 6, ends with the fragment “parti-”, and resumes as “tion” below Figure 3 on page 7. Most of page 7 below that short continuation is blank. Page 8 has nearly all references in the left column and only the tail of the last reference in the right. Page 10 similarly has a long left column and only a short terminal continuation on the right. The forced `\clearpage` boundaries in the reviewed `main.tex` contribute to the separation.

**Fix:** Reflow the end of the main text so that the conclusion reads continuously, with Figure 3 adjacent to the qualitative discussion. Permit the references/appendix to use remaining space where the course format permits, and balance the final columns. Do not reduce the already modest table/figure fonts to solve whitespace. Recompile and inspect every affected page, because changing one float can move several others. This must be verified on the revised PDF; a source edit alone does not close the issue.

### MINOR 2 — Figure 2 loses group identity in grayscale

**Evidence:** Figure 2 is readable in color, with adequate axis and legend text at page scale. However, every group uses the same solid line and circular marker. In the inspected grayscale render, Reflect and Pair-CE are particularly difficult to distinguish from their legend swatches; separation by vertical position is not a reliable encoding, especially where curves approach/cross.

**Fix:** Give the four groups distinct marker shapes and/or dash patterns, consistently in both panels, while retaining existing colors. Preserve means, errors, plotting range, and all groups. Recheck the grayscale page after regeneration. The existing red dashed border outlines in Figures 1/3 remain identifiable by shape and location, so those figures do not have the same severity of problem.

### MINOR 3 — Several captions require backtracking for essential definitions

**Evidence:** Table 1 says “rates” but does not itself identify the black/reflection pairing and twelve equally weighted shifts used for both-correct/disagree/same-wrong. Table 3 uses B/R/E without expanding them, Table 4 uses “E accuracy,” and Table 5 uses “Both,” “Disagr.,” and B/R/E. These are defined in the main text, so the full report is understandable, but a reader looking directly at a table has to reconstruct its population and notation. Figure 2 could similarly expand B/R locally.

**Fix:** Add a compact caption note: B = black, R = reflection, E = replication; paired outcomes are computed over 10,000 test images × 12 axial shifts with equal weighting. Expand the abbreviated metrics where needed. Keep the existing sample-SD and percentage/percentage-point distinctions. This is a caption fix, not a demand to add redundant numerical tables.

### MINOR 4 — Signed differences are paired with a direction verb that reverses their literal meaning

**Evidence:** Introduction line 25 says “lowers mean disagreement by” the macro that renders as **−0.58 ± 0.06** pp. The conclusion likewise says “decreases disagreement by” that negative difference. The actual data and intended direction are clear, but “decreases by a negative number” is an avoidable sign ambiguity.

**Fix:** Retain the signed numerical macro and write “changes disagreement by −0.58 ± 0.06 pp,” or use an explicitly positive magnitude with “reduces.” Apply the choice consistently to introduction/conclusion. Do not change the CSV difference, sign convention, or table values.

### MINOR 5 — Repeated scope defenses dilute a result that is already properly bounded

**Evidence:** The abstract begins with the evaluation procedure before explaining the exposed-border problem. Related Work, Results, the cost discussion, and Limitations repeatedly explain what the experiment does not establish. Examples include the additional “three points do not establish a general scaling law,” “does not imply … a general unseen-fill robustness benefit,” and repeated explanations that computed-JS timing is not pure-CE incremental overhead. These individual cautions are mostly true, but their accumulation makes the paper read partly as a defense of its scope. The contribution sentence also defines the study against a new loss or mechanism claim that the title never makes.

**Fix:** Open the abstract with the fill-change problem and the agreement-versus-correctness gap, then give the matched comparison and strongest supported result. Consolidate generic scope limitations in Section 5. Keep necessary local facts: twelve axial shifts, three seeds, descriptive SD, one held-out fill, and the actual unfavorable outcomes. Explain the timing implementation once near the timing result and reference it elsewhere if necessary. State the bounded empirical contribution directly. Do not remove negative measurements, relabel a weakness as a tradeoff, or add unsupported novelty.

### MINOR 6 — Reproduction commands have visual line breaks without shell continuation

**Evidence:** Appendix A displays `python -m src.evaluate` on one line followed by bare `--checkpoint`, `--output`, and `--device` lines. The reanalysis command has the same issue. On page 9, longer commands also wrap within a quote block. A reader can infer that the lines belong together, but copying the displayed block literally will not execute the intended command.

**Fix:** Use a verbatim/listing-style block with visible shell `\` continuation characters for continued commands, or state explicitly that each indented block is one shell command and provide a copyable script path. Keep separate commands visually separate. This requires no execution of the full campaign during a writing pass.

### MINOR 7 — Small method detail would make the learning-rate schedule independently exact

**Evidence:** Section 3.4 specifies an “epoch-level cosine schedule” but not its endpoint or when it steps. The inspected implementation uses `CosineAnnealingLR(..., T_max=epochs)` with default `eta_min=0`, and calls `scheduler.step()` after each completed epoch. A reader implementing from the PDF can otherwise choose a slightly different first/last epoch rate.

**Fix:** Add “PyTorch CosineAnnealingLR with T_max = 12 and eta_min = 0, stepped after each epoch,” or an equivalent short exact definition. This documents the executed protocol and must not change it.

## Numerical and methodological checks

- Recomputed group means and sample SDs from `results/summary.csv` agree with all seven displayed performance metrics in Tables 1/2.
- Headline paired means/SDs agree with `results/paired_summary.csv`; the per-seed rows agree with `results/paired_deltas.csv`. All three seeds have pooled ΔC > 0 and ΔD < 0.
- Seed 29 retains −0.17 pp clean and −0.13 pp E accuracy, with +0.3816667 pp same-wrong. Its upward marginal has ΔC = −0.0366667, ΔD = −0.6866667, and ΔW = +0.7233333 pp, matching the stated counterexample.
- The complete post-hoc table has the three stated adverse-primary-sign cells: seed 29 left/1, down/2, and up/2. Their displayed C/D/W changes match the file. No additional adverse primary-sign cell was omitted from that statement.
- Conditional mean/SD computations match the reported magnitude/direction values at their stated precision; the magnitude-four E mean is exactly about +0.345 pp, so the +0.35 display is a rounding choice rather than an effect discrepancy.
- Summed per-run training time is 2216.8808436 seconds, consistent with 2216.881 in the prose.
- The case file matches the shown labels/predictions and the repeated IDs 3 and 15. I did not independently rerun pixel provenance checks or the full saved-prediction reconstruction, and do not claim to have done so.
- The primary inference is descriptive, appropriately narrow, and does not need a new significance test, extra seeds, a loss sweep, or a 60-epoch rerun for this course-report purpose.

## Missing references

No mandatory missing reference was identified for the claims actually made. The closest consistency precedent is already cited: the source paper presents averaged two-view adversarial supervision plus JS and temperature scaling, while the present report explicitly uses ordinary softmax and no adversarial maximization. That is an appropriate algebraic relationship, not a claim of reproducing the original method. Source checked: [Tack et al., Consistency Regularization for Adversarial Robustness](https://cdn.aaai.org/ojs/20817/20817-13-24830-1-2-20220628.pdf). [AugMix](https://arxiv.org/abs/1912.02781) is also already included. This was a focused relevance check, not an exhaustive verification of every bibliographic field.

## Visual review of the inspected PDF

| Item | Observed result |
|---|---|
| Figure 1, page 2 | Real-image panels are large and sharp enough for their 32×32 source content. Labels and border outlines are readable; caption and displayed rightward shift agree. |
| Figure 2, page 5 | Axes, ticks, legend, and error bars are readable at page scale. Caption correctly identifies seed SD rather than confidence intervals. Color rendering is clear; grayscale group encoding needs the marker/dash fix above. |
| Figure 3, page 7 | Each label/prediction remains legible at full-page scale, though smaller than body text. Repeated image/shift panels are explicitly explained in the caption and text; retain the registered selection. Caption and case CSV agree. |
| Tables 1–5 | Columns align, values are legible, precision is generally consistent, and no clipping is visible. Table 2 is the smallest but still readable. Missing bold maxima are not a defect here: the report evaluates several outcomes and should not imply that the largest same-wrong value is best. |
| Body text/equations | No overlapping or clipped equations were observed. Heading hierarchy and typography are consistent. Several subsection titles wrap, but do not become unreadable. |
| Placement/whitespace | Table 1 follows its first discussion by a page and Table 3 by two pages. The severe issue is the interrupted conclusion and the large blank regions described in MAJOR 1. Page 2 also has visibly stretched paragraph spacing. |
| Consistency | Border annotations use the same red dashed convention in Figures 1/3. Figure 2 uses a stable group color mapping across its two panels. |

No compile-log pass, zero-overfull assertion, or visual approval of a later PDF is inferred from these observations.

## Submission verdict

**Almost ready for course submission.** Fix and visually verify the old-PDF layout issue first; the caption, grayscale, sign wording, and command formatting changes are straightforward improvements. The scientific result can stand as reported, including every adverse value and the limited short-budget scope. After writing-only fixes, the next review should inspect the actual newly compiled PDF independently and retain provisional semantic-acceptance status unless the host supplies stronger reviewer provenance.
