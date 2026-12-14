# Paper plan

Title: Same Shift, Different Borders: A Paired CIFAR-10 Study of Input Padding
Type: controlled empirical course study using the official CVPR 2026 template. Author: Anonymous; no name, ID or affiliation.
Assurance: draft. Plan semantic review is provisional: configured reviewer gpt-6-astra/xhigh, actual runtime identity unavailable; no different-family or conference-acceptance claim.

## Story and evidence

One question: with identical input geometry and retained pixels, how does an established two-view JS term change joint correctness and prediction agreement between black and reflection fill? Pair-CE is the decisive control. The answer is a modest observed improvement in the pooled seed means under this 12-epoch protocol, with residual common errors and a seed-conditional reversal. No new loss or general robustness method is claimed.

| Claim | Exact evidence | Scope and counterevidence | Section |
|---|---|---|---|
| Input fill is varied while displacement, flip, retained pixels and internal convolution padding are controlled | `src/transforms.py`, CPU/PyTorch tests, `results/run_audit.json`; Figure 1 | The entire clean-to-shift gap is not caused solely by fill; fixed zero-padded convolutions remain | 1,3 |
| The observed Pair-JS−Pair-CE both-correct difference is +0.54±0.33 pp and disagreement difference is −0.58±0.06 pp | `results/paired_summary.csv` metric rows; `results/paired_deltas.csv` seeds17/29/43; Table 1, SeedDeltasTable, Figure 2 | 12 epochs, CIFAR-10, ResNet-20, three paired seeds, artificial shifts; descriptive, no significance claim | 0,1,4 |
| Pooled clean/E means improve but seed29 clean/E regress; same-wrong increases slightly on average | paired metrics clean_accuracy/accuracy_E/same_wrong_rate; Table 1/2/3 | Means do not establish uniform transfer or fewer shared errors | 4,5 |
| Conditional means keep the pooled primary signs, but seed29/up has both-correct −0.03666667 pp despite disagreement −0.686666667 pp and same-wrong +0.72333333 pp | `results/by_magnitude.csv`, `results/by_direction.csv`, matching group/seed/condition; Figure 2 + Results direction text | Aggregated conditional means are distinct from individual seed-condition outcomes | 4,5 |
| Paired groups process twice the transformed inputs; observed Pair-JS and Pair-CE runtimes are similar | `results/summary.csv`, `research/model_compute.json`, `src/train.py`, `src/losses.py` | Pair-CE also computes/logs JS; sequential local runs do not identify marginal JS compute cost or establish speedup; memory includes resident data | 4 |

Claims are provisional pending the separate result-to-claim review. The generated CSVs, not hand-entered prose, are the numerical authority.

## Structure and budget

Main body: six sections, Introduction, Related Work, Controlled Protocol, Results, Qualitative Diagnosis and Limitations, Conclusion; Abstract is unnumbered, reproduction material is an appendix. Use at most eight main-body pages through Conclusion as a layout ceiling; references and appendix are separate. There is no minimum page count, fixed section-word quota or requirement to fill unused space. This is a course-paper layout choice, not a statement of current conference eligibility. Prefer a shorter complete paper to repetition or reduced legibility.

0. **Abstract** (roughly 180–220 words): define the question and matched control; identify established JS; give absolute Pair-CE/JS both-correct and disagreement plus paired deltas using generated macros; state 12 epochs, CIFAR-10/ResNet-20, three seeds and descriptive limited scope. Avoid unqualified transfer benefits.
1. **Introduction**: explain why joint correctness distinguishes useful agreement from shared mistakes; state What/Why/So What with the paired-control evidence. Figure 1 introduces the intervention. Credit prior CE+JS work; no first-invention language.
2. **Related Work**: synthesize input preprocessing, internal convolution padding/position information, translation/downsampling and two-view consistency. No paragraph or page minimum; only relevant evidence-based distinctions.
3. **Controlled Protocol**: split and train-only normalization; RGB-space geometric construction/valid mask; fixed ResNet-20 option A; four groups; average two CE terms plus lambda times symmetric JS; natural-log, float32, full-gradient implementation. Matched initialization/randomness/concatenated BN; pre-test 12-epoch lock and final checkpoint; twelve-shift evaluation, equal weighting and exhaustive outcome partition. Put detailed replay commands in appendix.
4. **Results**: MainResultsTable, FillResultsTable, SeedDeltasTable and Figure 2. Report all magnitudes and directions using seed-paired mean/sample SD; distinguish aggregated signs from seed29/up reversal. Discuss seed29 clean/E regressions and mean same-wrong increase. Report transformed-input counts, times and observed allocated memory with the Pair-CE raw-JS-computation caveat.
5. **Qualitative Diagnosis and Limitations**: Figure 3 registered success/regression/same-wrong cases. State only two original IDs occur, each repeated across shifts, and regression/samewrong columns overlap. No prevalence or visual-diversity inference. Integrate the short budget, small seed count, fixed dataset/backbone, artificial shifts and MPS nondeterminism with the limits of the actual claims.
6. **Conclusion**: answer the conditional question concisely; observed modest joint improvement with remaining shared errors and nonuniform conditional outcomes.
A. **Reproduction appendix**: complete PerRunResultsTable (12 rows), environment/data access, saved-prediction reanalysis and training commands, checkpoint/selection rules. Explain companion CSV/provenance availability; no invented hosted URL or claim that raw predictions are printed in the PDF.

## Figure and table plan

| Item | Comparison / purpose | Evidence and placement |
|---|---|---|
| Figure 1 | Official image0 clean/B/R/E with dx4,dy0; mark newly filled strip and show matching retained content | `results/figure1_borders.pdf`, `figures_provenance.json`; Introduction. Caption names true pixels and input-fill intervention; not a method-performance plot |
| Figure 2 | Pair-JS−Pair-CE metric changes at magnitudes1/2/4 with seed sample SD | `results/figure2_magnitude.pdf`, magnitude CSVs; Results. Caption says three paired seeds, pp and SD, no CI/independent-shift claim |
| Figure 3 | First two registered seed17 magnitude4 cases in each success/regression/same-wrong condition; 3×6 grid | `results/figure3_cases.pdf`, `cases.csv`, `figures_provenance.json`; full-width in Section5. Label actual predictions and category overlap; no reselection |
| MainResultsTable | Four-group clean and outcome partition plus runtime/epoch time/memory | `paper/generated_results.tex`, `results/group_summary.csv`, `summary.csv`; Results |
| FillResultsTable | B/R/E accuracy and paired differences | generated table and CSVs; Results |
| SeedDeltasTable | All seven per-seed paired changes | generated table, `paired_deltas.csv`; Results |
| PerRunResultsTable | All 12 registered runs, seven performance metrics and costs | generated table, `summary.csv`; Appendix; may split layout to preserve legibility without omitting rows |

Direction analysis may be compact prose or a small table generated from the existing direction CSV. All figures already exist; no invented diagram or additional experiment is required.

## Citation scaffolding and implementation

Use verified keys from `paper/references.bib` and `research/related_work.md`; do not generate references from memory. Intro/Related: `tack2022consistency`, `hendrycks2020augmix` for established consistency, `zhang2019making` for translation/downsampling, `kayhan2020translation` / `islam2024position` for internal-padding context, and verified preprocessing studies where relevant. Protocol: `krizhevsky2009learning`, `he2016deep`, `pytorchPad` for dataset, architecture and operational padding definition. These citations are a scaffold, not a requirement to cite every bibliography entry. Do not attribute details to inaccessible full text. Final citation-context audit is separate.

Import generated numeric macros/tables with graphicx/booktabs. Use official `cvpr.sty` with `pagenumbers`, author Anonymous and no review paper ID. Preserve readable plots/tables; render and inspect every page. All claims must satisfy the negotiated acceptance contract. Plan review and concrete fixes are in `paper/PLAN_REVIEW.md`; manuscript prose does not discuss review/model identities.
