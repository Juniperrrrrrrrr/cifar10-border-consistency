# Paper-plan review — Phase 1

Date: 2026-12-14. Reviewer: fresh native subagent `/root/paper_plan_review`.
Configured invocation: `gpt-6-astra`, `xhigh` (as reported by executor); actual runtime model/family and effort identity are unavailable. This is a completed provisional semantic review, not verified different-family acceptance. Scope is the empirical course paper, not conference acceptance. No external personal files were read.

## Decision

The proposed outline needs targeted revision before drafting. Its paired-control narrative is sound and the existing results are sufficient for the limited claim. No additional experiment is required. Do not inflate a short empirical study to satisfy a page minimum.

## Review findings and minimum fixes

1. **Conditional evidence is incompletely specified.** The proposed “magnitude/direction summaries” could hide a reversal after seed averaging. Independent recomputation from `results/by_direction.csv` confirms seed 29/up: both-correct −0.03666667 pp, disagreement −0.686666667 pp, same-wrong +0.72333333 pp. Include it in Results. Across-seed means for every magnitude/direction retain the pooled signs; those statements must explicitly name their aggregation level. The observed reversal demonstrates why lower disagreement is not synonymous with higher correctness.
2. **“Raises” risks being read as a general causal guarantee.** Use “the observed seed-paired mean difference was” or equivalent and bind the result to 12 epochs, CIFAR-10, ResNet-20, three seeds, artificial shifts and the fixed implementation. Matched control is strong evidence within the experiment; three seeds do not establish significance or universal transfer.
3. **Scope and paper status need a stable home.** The title already says CIFAR-10. The abstract must state the short budget and seed count. State course/template status once, preserve Anonymous in the visible PDF and metadata, and keep reviewer/model/process history outside manuscript prose.
4. **Loss normalization and cost interpretation are material.** Write the averaged two-view CE plus lambda times JS, including both one-half factors and natural logs. `src/train.py` calls the same pair-loss function for lambda 0 and 1; Pair-CE computes/logs raw JS too. Thus observed near-equal runtime is a comparison of these implementations, not a benchmark of JS versus an implementation with JS computation removed. Mention this alongside single- versus paired-input counts.
5. **Evidence and citation scaffolding are too loose.** Explicitly map Figure 2 to magnitudes only; direction results require prose/table coverage. Map key citations by role and use local verified records; this review does not replace the final citation-context audit. “Complete evidence” must mean the registered outcome/cost tables and accessible provenance, not millions of prediction rows inside the PDF.
6. **Page pressure is unnecessary.** Section word counts are estimates, not acceptance thresholds. Use the official CVPR template for this course paper; no invented conference submission status. Target at most eight main-body pages through Conclusion, with the run ledger/reproduction appendix and references outside that count. A shorter complete paper is acceptable. Prefer cutting duplicated prose to shrinking figures or adding filler.

## Evidence checked

Read the proposal, 18-assertion contract, narrative, protocol and budget lock; `summary.csv`, paired tables, magnitude/direction tables, case selection and figure provenance; generated LaTeX tables, train-only statistics, model-compute and run-audit records; relevant loss/training implementation and repository replay instructions. Recomputed all seven paired means/sample SD from the three delta rows. Independently compared conditional Pair-JS and Pair-CE rows. The primary means +0.54305556 pp both-correct and −0.57833333 pp disagreement reproduce, as do seed29 pooled clean/E regressions and mean same-wrong +0.03527778 pp. The six Figure 3 entries contain only original IDs 3 and 15; regression and same-wrong entries duplicate the same two image-shift cases. Report that limitation, not six independent examples.

The raw predictions were not exhaustively reaudited here; the existing deterministic audit and separate result-to-claim review supply that layer. No PDF exists for final layout acceptance yet. Source experiment files and numerical results were not modified.

## Outline scores (diagnostic reviewer judgments, not scientific acceptance)

- Logical flow: 8/10; one coherent paired-control question.
- Claim–evidence alignment: 7/10 before fixes; conditional reversal and implementation-cost qualification needed.
- Missing experiment/analysis coverage: 8/10; existing evidence suffices, but direction/seed evidence must appear.
- Prior-work positioning: 8/10 conditional on the final context audit; established CE+JS must be credited.
- Page-budget feasibility: 8/10; feasible without fixed word minima or filler.

## Revised outline disposition

The accompanying revised `PAPER_PLAN.md` applies these minimum fixes. Provisional approval to draft against that outline; final numerical, citation and rendered-PDF checks remain outstanding.
