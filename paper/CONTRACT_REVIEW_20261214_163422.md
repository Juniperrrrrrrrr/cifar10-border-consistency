# Acceptance-contract review — Phase 1.5, round 2

Date: 2026-12-14. Reviewer: fresh native subagent `/root/paper_plan_review`, continued in the same context for negotiation. The executor explicitly accepted the identified revisions and resubmitted the revised candidate for round 2.

Configured invocation: `gpt-6-astra` / `xhigh`, as reported by the executor. Actual runtime model/family and effort identity: unavailable. Semantic acceptance: **provisional**. This is not external/different-family certification, final-PDF acceptance, scientific significance or a conference outcome.

## Preserved first-round pushback

The original assessment and six numbered revision demands, ending in a negative verdict, are preserved verbatim in `paper/CONTRACT_REVIEW_20261214_163258.md`. The initial proposed contract is preserved in `paper/PAPER_ACCEPTANCE_CONTRACT_input_20261214_163258.md`. Round 1 objected to unbounded “complete evidence,” abstract-only numeric tracing, missing loss normalization/setup specifics, missing seed-conditional reversal, incomplete cost interpretation and potential anonymity/page-padding gaps. Those demands were substantive, not optional stylistic suggestions.

## Individual round-2 checks

These results judge whether each assertion is concrete, supported and feasible. They do **not** claim that a not-yet-written PDF satisfies them.

| Item | Round-2 finding | Evidence basis / later gate |
|---|---|---|
| 1 | Accept: visible anonymity, metadata and template status are explicit | User instruction; final PDF and metadata inspection pending |
| 2 | Accept: dataset/backbone/seed/budget scope and prohibited overclaims are checkable | Locked protocol and existing three-seed measurements |
| 3 | Accept: all empirical content has source/selector coverage; units and rounding are defined | CSV/claim-ledger/generated-table comparison; final claim audit pending |
| 4 | Accept: matched primary control and single-group limits are explicit | Run audit confirms matching initialization/augmentations; training code concatenates B/R |
| 5 | Accept: input-fill intervention and fixed convolution boundary are distinct | Transform/model/protocol inspection supports this boundary |
| 6 | Accept: operational scale, fill, sign, crop, flip and training-shift set are concrete | Protocol and transform implementation; no unsupported axial-only training assumption |
| 7 | Accept: averaged CE and both symmetric JS weights are specified | Direct read of `src/losses.py` confirms float32, natural logs, reductions and undetached branches |
| 8 | Accept: split, normalization, backbone and optimizer are finite reproducibility facts | Saved statistics/configs and model/training source |
| 9 | Accept: final-only checkpoint and pre-test lock join exact evaluation counts | Lock/run audit/evaluation records; held-out replication is feasible as stated |
| 10 | Accept: exhaustive outcome partition, equal pair weights and seed SD are defined | Saved summaries; paired delta means/sample SD independently recomputed for all seven metrics |
| 11 | Accept: finite four-group/seven-metric/cost inventory plus exactly 12 run rows | Existing generated tables and complete `summary.csv`; layout placement remains to check |
| 12 | Accept: all paired seed differences and unfavorable pooled evidence are required | Seed29 clean−0.17pp/E−0.13pp; mean same-wrong+0.03527778pp in actual CSVs |
| 13 | Accept: both aggregation levels and the actual primary counterexample are mandatory | Independent read/recomputation of magnitude/direction CSV rows confirms seed29/up both-correct−0.03666667pp, disagreement−0.686666667pp, same-wrong+0.72333333pp |
| 14 | Accept: genuine sources and deterministic selections are checkable, with dependence disclosed | Figure provenance/cases show ID0 intervention and six entries from IDs3/15; regression/same-wrong overlap is real |
| 15 | Accept: established-method credit and context fidelity have a named final gate | Bibliography/local literature records exist; this contract review does not replace fresh citation audit |
| 16 | Accept: timing/memory/input-count boundaries include the material baseline implementation caveat | `pair_loss` computes JS even at coefficient0; current runtime comparison cannot isolate marginal JS computation |
| 17 | Accept: compile/render/readability requirements and ceiling are finite; no minimum/filler | Final compilation and all-page visual inspection are pending, not presumed passed |
| 18 | Accept: reproduction/access statement and finite evidence inventory replace unbounded raw-data-in-PDF demand | Repository replay commands and companion artifacts already exist; any future URL must be verified or omitted |

The revised contract retains 18 sequential assertions and covers every headline contribution, finite evidence completeness, input and model scope, negative outcomes, uncertainty unit, cost boundaries, anonymity and actual delivery. It requires no new experiments and adds no page minimum or speculative audit machinery. The quantitative results remain unchanged.

## Disposition

No unresolved revision demand remains. The executor may proceed to writing against the now-frozen contract. `status: accepted` records negotiation; `semantic_assurance: provisional` and `final_pdf_assertion_status: ungraded` prevent that status from being mistaken for completed paper acceptance. Final grading must still read the completed PDF and companion evidence, resolving every undisputed violation before claiming completion.

CONTRACT_ACCEPTED: yes
