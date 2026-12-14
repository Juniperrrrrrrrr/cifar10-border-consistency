# hendrycks2020augmix — KEEP

Review completed: 2026-12-14. Acceptance: provisional. Required fixes: none.

Existence and metadata are verified. The [official ICLR 2020 record](https://iclr.cc/virtual_2020/poster_S1gmrxHFvB.html) and [arXiv record](https://arxiv.org/abs/1912.02781) match the title, six authors in order, venue and conference year. The paper uses “Ekin D. Cubuk”; ICLR expands the middle name. A 2019 initial preprint date is compatible with the 2020 conference citation. The existing URL identifies the correct paper.

| Actual use | Verdict | Evidence |
| --- | --- | --- |
| `paper/sections/1_introduction.tex:19` — supervised learning with JS has a precedent in AugMix | SUPPORTS | [Section 3, pp. 3–4](https://arxiv.org/pdf/1912.02781), pseudocode and Eq. (1), combine a supervised classification term and JS. |
| `paper/sections/2_related_work.tex:28` — supervised learning plus JS across original and augmented views | SUPPORTS | Eqs. (1)–(2) use the original and two augmented predictions. The [official training implementation](https://github.com/google-research/augmix/blob/master/cifar.py) confirms clean-image cross-entropy plus three-view JS. |

The present wording identifies a precedent accurately. AugMix's default loss is not the manuscript's exact averaged supervised two-view objective; no such equivalence is asserted. This source does not establish the manuscript's border-fill results.

Limitations: OpenReview's direct PDF endpoint requested browser verification; the complete author-posted arXiv v2 PDF was accessible and inspected. No experiments were replicated. This review covers only this entry and its two actual TeX uses, without consulting other audit conclusions. Actual model/effort and orchestration independence are not independently attested.

Requested model: `gpt-6-astra`; requested effort: `ultra`; actual model: `null`; actual effort: `null`; independence: `unknown`; review_completed: `true`; acceptance: `provisional`.
