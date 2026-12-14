# Authoring log

## Scope and inputs

- Writer: native delegated executor, no separate external writing worker configured. Assurance: draft.
- Applied installed `.vendor/aris/skills/paper-writing/SKILL.md`, `paper-write/SKILL.md`, `paper-compile/SKILL.md`, and `shared-references/writing-principles.md`.
- Followed the accepted `PAPER_PLAN.md` and frozen `PAPER_ACCEPTANCE_CONTRACT.md`; manuscript writing began only after `CLAIMS_FROM_RESULTS.md` existed and the parent reported accepted contract round 2.
- Read factual inputs: `NARRATIVE_REPORT.md`, protocol, loss/transform/training source, generated numerical tables/macros, figure wrappers, paired conditional CSVs, normalization statistics, model-compute definition, environment, README, verified related-work notes and bibliography.
- Ownership is limited to `main.tex`, `math_commands.tex`, `sections/*.tex`, this log, and compilation outputs. No data, bibliography, figure, protocol, or generated numerical table was changed.

## Decisions

- Author is exactly Anonymous, with anonymous PDF author metadata; official `cvpr.sty` uses `pagenumbers` without a review ID.
- Kept the modest aggregate result as the main story, with all seven paired seed deltas and explicit seed-29/up and post-hoc joint-condition counterexamples.
- Cited established CE+JS precedent, especially Tack et al. (AAAI 2022), separately from AugMix context.
- Both primary absolute metrics and headline deltas use generated macros. Four generated tables and all three generated figure wrappers are imported without alteration.
- Explained shared BN forward, 80 nonzero train displacements, fill-before-normalization, train-only population moments, option-A shortcut, all-parameter weight decay, final checkpoint, and dependent-shift reporting.
- Runtime explicitly notes both pair paths compute/log JS; observed memory includes resident data and is not exact peak memory. MAC definition excludes non-convolution/linear operations and backward.
- No significance, uniform gain, new-loss, feature-mechanism, public-repository, or conference-acceptance claim.
- Plan/contract-specific concise related work overrides generic skill minimum-page prescriptions; no filler or blanket bibliography citation was added. The verified bibliography is parent-owned, so uncited entries were preserved in source and BibTeX emits only cited entries.

## Verification status

Initial draft compiled successfully with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`; PDF is 10 pages: 7 main-body pages through Conclusion, 1 reference page, 2 appendix pages. `main_round0_original.pdf` preserves this initial compiled state. PDF author metadata is Anonymous. First build encountered a missing Courier TFM; using the installed Computer Modern monospaced family (`ttdefault=cmtt`) resolved the problem without changing the official style or body font. Final LaTeX log has no undefined citation/reference, overfull, or underfull warnings. The `pdftotext` and `pdffonts` executables are unavailable on PATH, so those command checks were not completed by this writer. Parent owns independent rendered-page inspection, font inspection, claim audit, citation audit and final contract grading.

After the round-zero snapshot, corrected the compact-record reconstruction command to `python scripts/build_evidence.py --runs-root results/runs`, clarified that figure rebuilding needs downloaded public images, changed Figure-3 discussion from columns to conditions, and moved the Figure-1 invocation earlier in the introduction to keep it nearer its first reference. Recompiled successfully at 16:45:08 on 14 December 2026: 10 pages, 371,862 bytes, Author=Anonymous, no undefined references/citations or overfull/underfull diagnostics. The current LaTeX shipout sequence puts Figure 1 on page 2, Figure 2 on page 5, Figure 3 on page 7, references on page 8, and appendix on pages 9–10. Figure placement/page mapping is from the LaTeX build record, not an independent visual inspection. Attempts to use `fitz` and `pypdf` in the Anaconda interpreter also found those modules unavailable; the parent will perform rendered and text/font checks through its available PDF tooling.
