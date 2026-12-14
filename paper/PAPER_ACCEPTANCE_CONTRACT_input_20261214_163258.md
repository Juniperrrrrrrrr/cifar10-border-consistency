# Paper acceptance contract (proposed)

1. The author block is Anonymous, without name, student ID or institution.
2. The abstract states CIFAR-10, ResNet-20, three training seeds and the uniformly reduced 12-epoch budget.
3. Every abstract result traces to a CSV row and uses percentage points for paired differences.
4. Pair-CE is the primary ablation with the same inputs, concatenated BN path, initialization and augmentation schedule as Pair-JS.
5. The method distinguishes input fill from fixed internal convolution padding and does not assign all clean-to-shift differences to fill.
6. The RGB transformation occurs before normalization; B/R/E and reflect non-repetition, shift sign, shared flip and valid mask are described correctly.
7. The JS equation has KL(p||m) and KL(q||m), class sum then batch mean, lambda1 versus lambda0, no detached branch/mixture.
8. Split sizes, split seed, train-only population statistics, SGD/cosine schedule, option A shortcut and final-epoch selection match saved configs.
9. Evaluation uses 37 inputs/image, 12 axial shifts, 370,000 inputs and 120,000 B/R pairs/model; E was absent from training/validation.
10. Both-correct is the primary quality metric; disagreement and same-wrong accompany it and the outcome partition equals one.
11. Main tables show four-group means/sample SD, B/R/E fill accuracy, training time and observed allocated memory; all 12 run rows are present somewhere in the PDF.
12. Per-seed Pair-JS−Pair-CE deltas are reported, including seed29 clean/E regressions and the mean same-wrong increase.
13. Figure2 and text disclose seed SD, not independent shifts or confidence intervals; magnitude/direction means are checked for reversal.
14. Figure1 uses true ID0 pixels and marks added border. Figure3 follows registered ordering/conditions; repeated IDs and overlapping condition examples are disclosed without substituting visually appealing examples.
15. CE+JS is credited as established (Tack et al. and AugMix context); no first-invention or universal-robustness claim is made.
16. Runtime boundaries and observed MPS allocated-memory sampling are explicit; no unsupported speedup or exact-hardware-peak claim appears.
17. The PDF compiles with resolved references and citations; all pages are rendered and inspected, with no clipped text or illegible tables.
18. The PDF contains the complete real experimental evidence; no unrun lambda sweep, fictitious review score, or invented GitHub URL appears.

Negotiation: pending fresh reviewer; draft assurance, deterministic checks and provisional semantic review kept separate.
