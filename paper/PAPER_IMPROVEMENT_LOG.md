# Paper improvement log

## Round 0

Compiled original: 10 pages (7 main body, 1 references, 2 appendix), Anonymous per original user preference; preserved as main_round0_original.pdf. No experimental values changed.

## Round 1

Fresh source/PDF review: `review_round1.md`, actual score7/10 for course readiness, Almost. Configured gpt-6-astra/xhigh, runtime identity unavailable, semantic acceptance provisional. All10 pages and one grayscale page were actually inspected.

Implemented:
- User explicitly changed the author to Bing Zhao, no institution or student ID; updated visible block, PDF metadata, and user-amended contract1.
- User requested less blank space. Removed two forced clearpage boundaries and added final-column balancing. The PDF reflows to9 pages without deleting evidence or shrinking fonts.
- Figure2 retains numeric data but distinguishes all four groups with markers and line patterns in grayscale; axis/caption define paired denominator.
- Caption notes expand B/R/E and paired-metric populations; regenerated from the evidence script.
- Replaced ambiguous directional verbs paired with negative deltas; retained every signed numeric value.
- Removed repeated generic caveats, retained adverse results and the consolidated limitation discussion, and put the fill-change question first in the abstract.
- Appendix commands now have literal shell continuation characters; public-record macro reconstruction explicitly uses --runs-root results/runs, with data needed only for pixel figures.
- Specified T_max12, eta_min0, scheduler stepping after each epoch, matching the existing code.
- Added a factual ARIS workflow/version pointer for the course requirement, separating actual checks from provisional semantic judgments.

Round1 PDF snapshot: main_round1.pdf (local). Root rendered and inspected the revised pages; final independent claim/visual check is pending. No training, predictions, numerical settings, or registered cases changed.

## Round 2

Fresh final review is running on the9-page actual PDF. It identified six exact half-way decimal display ties; presentation is now consistently Decimal ROUND_HALF_UP at two places. Raw CSVs and all statistical computations are unchanged; `research/rounding_check.json` records the six source selectors and byte-identity check for nine raw result tables. Recompiled and rendered again. Final score and formal claim-audit verdict will be recorded only after the reviewer returns.

Final fresh Round2 result: actual8.5/10 for course readiness, Yes. Formal paper-claim audit PASS:300records (97exact matches,203valid rounded displays),112input hashes checked. Every revised page was actually viewed; BingZhao/no affiliation and reduced blank space satisfy user requirements. Remaining float proximity/typography comments are optional, with no critical/major content defect. Semantic assurance is same-family/provisional; no conference acceptance or verified-runtime identity claim.
