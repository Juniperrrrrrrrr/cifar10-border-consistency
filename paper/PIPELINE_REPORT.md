# ARIS paper workflow report

Venue formatting: official CVPR 2026 author-kit, for a course report. Author: Bing Zhao, no affiliation/student ID. Assurance: draft (default), semantic review: provisional, no conference acceptance claim.

| Phase | Actual outcome | Evidence |
|---|---|---|
| Experiment planning/implementation | Locked controls,verified transforms/loss,real campaign | protocol,run_audit,aris_log |
| Evidence-to-claim | Bounded aggregate claim supported; all counterexamples retained | CLAIMS_FROM_RESULTS,raw review |
| Paper plan/contract | 2 real negotiation rounds,18checkable assertions accepted provisionally; subsequent author/layout amendments explicitly requested by user | PLAN_REVIEW,CONTRACT_REVIEW,contract |
| Figures | 3 real pixel/prediction figures; no generated-image substitute | source CSVs,case/provenance files |
| Draft/write/compile | Complete English paper, 9 pages after user-requested whitespace reduction | main.tex,sections,main.pdf |
| Improvement1 | Actual score 7/10,Almost for course report; implemented source/PDF findings | review_round1,improvement log |
| Improvement2 | Actual score 8.5/10,Yes for course report; 9 pages visually inspected | review_round2 |
| Numeric claims | PASS: 300 records, 97 exact/203 rounded, 112 source hashes | PAPER_CLAIM_AUDIT |
| Citations | 13 cited entries, 16 uses, all KEEP after actual fresh per-entry primary-source checks | CITATION_AUDIT,citation_reviews |
| Contract final check | All 18 local assertions fulfilled; hosting verification recorded separately | CONTRACT_FULFILLMENT |
| PDF inspection | Poppler rendering,all pages seen,pypdf text/fonts/author metadata checks | pdf check records |

Formal proof audit was not invoked: this empirical paper contains no theorem/lemma/proof requiring that workflow. Optional cross-family semantic certification, optional kill-argument multi-agent workflow and opt-in integrity-forensics were not run; no fabricated artifacts or certification are claimed. The available native semantic reviews remain provisional, while deterministic numerical and reproduction checks have their own recorded results.

The real skill versions, inputs, outputs, adopted fixes,review identity limits and publication history are in `research/aris_log.md`. All stages used the same pinned ARIS installation. Final public source/PDF locations and commit are in `submission/README.md`.
