# ARIS novelty-check Phase C — fresh reviewer response

Review date: 14 December 2026 (Asia/Shanghai).

## Finding

**PROCEED WITH CAUTION, 5/10, for the proposed course-scale controlled empirical study.** The modest positioning is supported. The loss family, two-view consistency idea, image-padding sensitivity and architectural boundary effects are established. The potentially useful contribution is the measured behavior under this particular matched input-fill intervention, including the same-two-view supervised control and held-out replication fill. No inspected primary source established that this exact protocol has already been published; this is not evidence of firstness, and it is not a novelty PASS.

The specific reason for caution is that the remaining difference is predominantly the controlled evaluation setting, not a new learning mechanism. Its value depends on an informative, honestly reported result, including a null or adverse result. No named published paper found in this review warrants ABANDON under the skill's verdict limits.

## Inputs and scope

Read: `research/related_work.md`, `research/search_log.md`, `research/protocol.md`, `paper/references.bib`, the installed `novelty-check/SKILL.md`, and its reviewer-backends/review-tracing references. No project-external personal research was read. I did not inspect the paper manuscript, code, training runs or test predictions; conclusions concern the supplied protocol and positioning.

The review independently used public web queries and primary publisher, conference, author-preprint and author-repository sources. An opened HTML/PDF is not automatically a completed full-text reading: the section-level reading and access limits are recorded below. This Phase C review does not repeat every Phase B search, and exhaustive coverage is not asserted.

## Claims and closest prior work

| Project question | Closest verified overlap | Defensible difference / limit |
|---|---|---|
| Does changing B/R fill at the same translation change predictions? | Tang et al. (ICIAP 2019) directly study input-padding preprocessing; Islam et al. (IJCV 2024) study canvas colors, padding and boundary-dependent classification. | The supplied protocol matches the surviving original-image pixels and crop/shift, keeps internal padding fixed, and compares B/R within each pair. This isolates that input intervention, not the internal reason a network responds to it. |
| Does adding JS improve both-correct accuracy over Pair-CE? | AugMix (ICLR 2020) uses prediction JS and explicitly discusses a two-distribution variant. **Tack et al. (AAAI 2022), omitted from the existing list, use the even closer structure of averaged cross-entropy over two augmented/attacked views plus two-view JS.** | Tack uses adversarially perturbed augmentations and temperature scaling. The present deterministic fill pairing and no-JS comparison are a setting/ablation adaptation, not a new objective. |
| Does a B/R-trained model transfer to E? | Generalization to unseen changes is already a motivation of AugMix and Tack et al. | E is a particular held-out input-fill test. Improvement here would not establish robustness to arbitrary corruptions, attacks or real camera motion. |
| Does consistency establish translation invariance or remove position information? | Zhang (ICML 2019), Kayhan and van Gemert (CVPR 2020), and Lin et al. (ICML 2023) address downsampling, boundaries and position-information measurement. | No. The supplied protocol appropriately avoids these claims. Agreement may increase because both views become wrong; both-correct and same-wrong retain essential information. |

Primary evidence: [Tang publisher abstract](https://link.springer.com/chapter/10.1007/978-3-030-30645-8_31); [Islam preprint §§IV–VI](https://arxiv.org/html/2101.12322v1); [AugMix §3 and Algorithm 1](https://arxiv.org/html/1912.02781v2); [Tack official AAAI PDF, pp. 3–4 of PDF](https://cdn.aaai.org/ojs/20817/20817-13-24830-1-2-20220628.pdf); [Zhang PMLR](https://proceedings.mlr.press/v97/zhang19a.html); [Kayhan author preprint §4](https://arxiv.org/html/2003.07064v2); [Lin PMLR](https://proceedings.mlr.press/v202/lin23k.html).

## Additional neighbors found independently

1. **Jihoon Tack, Sihyun Yu, Jongheon Jeong, Minseon Kim, Sung Ju Hwang and Jinwoo Shin, “Consistency Regularization for Adversarial Robustness,” AAAI 2022.** Add this when explaining that mean two-view CE plus JS is established. The official PDF's objective includes adversarial inner maximization; the project does not. This is a closer algebraic precedent than simply contrasting AugMix's three views with the project's two. The AAAI landing page was access-denied, but the [official PDF](https://cdn.aaai.org/ojs/20817/20817-13-24830-1-2-20220628.pdf) and relevant objective were accessible.

2. **Mosammath Shahnaz and Ayatullah Faruk Mollah, “On the Performance of Convolutional Neural Networks with Resizing and Padding.”** The publisher recommends year **2023**, LNNS 404, pp. 51–62, despite first-online date 28 June 2022. Its abstract compares resizing and input padding, including estimated backgrounds. This is another direct input-preprocessing neighbor. Full text was unavailable, so exact experimental overlap remains unresolved. [Publisher](https://link.springer.com/chapter/10.1007/978-981-19-0105-8_6).

3. **Zhiwei Li, Yitian Pang, Weining Wang, Zhenan Sun and Qi Li, “TTP: Test-Time Padding for Adversarial Detection and Robust Adaptation on Vision-Language Models.”** The author record says accepted to CVPR 2026; first arXiv submission 18 December 2025, latest version inspected dated 23 March 2026. The abstract uses input-padding-induced feature changes for detection and trainable padding for test-time adaptation. It is relevant to input padding and robustness, but not evidence of the same from-scratch CIFAR B/R training protocol. Only the abstract/metadata were inspected; CVPR proceedings pages were not verified. [Author record](https://arxiv.org/abs/2512.16523).

4. **Anas Hajbi, “Closing Equivariance Shortcuts: Per-Channel Normalized Regularization, Cross-Architecture Symmetry Transfer, and Modular Equivariance Buffering,” arXiv:2612.08152 (December 2026 preprint).** The recent search found a genuine input-boundary comparison: §5.3 discusses circular-wrap versus zero-filled shift augmentation. Its principal regularization operates on feature-map equivariance and its controlled models use circular convolution padding. This is adjacent evidence against broad novelty of controlled border comparisons; it does not establish the B/R-plus-JS protocol. No peer-reviewed venue was verified. [Author record](https://arxiv.org/abs/2612.08152), [§§4.1 and 5.3](https://arxiv.org/html/2612.08152v1).

The first two additions are most useful for the short related-work discussion. The others can remain in the search audit rather than unnecessarily enlarging the scientific scope.

## Metadata check and actual correction

**Corrected one existing bibliography entry and its related-work row:** `yang2023random` keeps its key for compatibility, but `year` is now **2024**. Springer explicitly recommends citing Yang, Zhong, Huang, Bao and Yuan (2024), CCIS 1943, pp. 3–18. The note separately preserves AusDM 2023 and the first-online date, 5 December 2023. The existing author order was correct. The downloadable BibTeX endpoint was inaccessible; the on-page recommended citation supplied the correction. [Publisher citation block](https://link.springer.com/chapter/10.1007/978-981-99-8696-5_1).

The existing ResNet 2016, Zhang 2019, AugMix 2020, Tang 2019, Islam 2024, Lin 2023 and Gavrikov 2023 metadata checked here agree with primary records. In particular, Gavrikov's authors' repository confirms pages 3981–3990; its CVF HTML was unavailable in this review. The CIFAR creator/report distinction in the supplied document agrees with the official dataset page. These checks do not certify every DOI or software-documentation field. [ResNet CVF](https://www.cv-foundation.org/openaccess/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html), [ICLR 2020 listing](https://iclr.cc/virtual_2020/papers.html?filter=keywords&search=distributed), [Islam publisher](https://link.springer.com/article/10.1007/s11263-024-02069-9), [Gavrikov author citation](https://github.com/paulgavrikov/padding_robustness), [CIFAR official page](https://www.cs.toronto.edu/~kriz/cifar.html).

The two existing recent records were also independently verified: Kuang, Carmichael and Purdom are listed in ICML 2026/PMLR 306, pp. 61236–61266; Fu et al.'s arXiv:2612.05489 record is dated 3 December 2026 and does not supply a verified peer-reviewed venue. Both concern architectural mechanisms rather than this matched input-fill experiment. Their abstracts/metadata, not complete texts, were inspected. [Kuang PMLR](https://proceedings.mlr.press/v306/kuang26a.html), [Fu author record](https://arxiv.org/abs/2612.05489).

No new bibliography entries or methodological changes were made by this reviewer; the additional sources above are recommendations to the executor.

## Reading limits and search coverage

- **Tang 2019:** publisher abstract and metadata only. The [authors' laboratory publication page](https://iplab.dmi.unict.it/publication/) points back to the subscription publisher page, while the [institutional repository record](https://www.iris.unict.it/handle/20.500.11769/372018) lists no attached file. Full text remains unverified.
- **Shahnaz–Mollah:** publisher abstract/metadata only; subscription full text unavailable.
- **Islam:** publisher metadata plus selected public-preprint sections on canvas construction, classification and distance-to-border. The journal full text was not accessed; identity with every journal revision is not asserted.
- **AugMix and Tack:** selected method/objective passages, not full end-to-end readings. **Yang and Kayhan:** selected public-preprint method/related sections. **Lin, Zhang, Kuang, Fu and TTP:** primarily abstract/metadata-level checks. **Hajbi:** selected experimental design and boundary-control passages.
- Broad queries used padding/consistency/JS, reflection/replication, input-padding classification and exact-title searches; recent queries included `after:2026-06-14` and, once, `before:2026-12-15`. Search-engine date filters and indexing are incomplete. A query without a relevant hit is not proof of absence. The trace retains the actual query strings.
- The inherited search log's historical “Phase C unavailable” statement described its creation time. This file records the subsequently completed bounded Phase C response; it does not retroactively imply a reviewer was available earlier.

## Suggested positioning and disposition

Recommended wording:

> We conduct a controlled CIFAR-10 study of established prediction-consistency training, comparing matched black and reflected input fills at identical translations, with an equally supervised two-view control and evaluation on a held-out replicated fill.

“Controlled replication/extension of established ideas” is acceptable for the course context if it is clear that this is not an exact numerical reproduction of an identified published experiment. “Controlled empirical adaptation/extension” is more precise. Retain the supplied restrictions on firstness, reflection superiority, arbitrary robustness and translation invariance. Preserve the planned test lock and paired-seed reporting; they determine the credibility of the empirical finding but were not audited here.

## Reviewer provenance

Configured route: Codex native `collaboration.spawn_agent`, requested model `gpt-6-astra`, requested effort `xhigh`, source **host spawn configuration as declared in the task**. Actual runtime model/effort and executor model were not attested by a host event available to this reviewer; those fields remain null. Fresh-review context is caller-declared. Semantic acceptance is **provisional**, model-family independence is **unknown**, and no cross-family or independently verified acceptance is claimed.

The substantive review is complete within the bounded literature-check scope, with the explicit full-text and exhaustiveness limits above. It is not a completed full-text audit of every citation, experiment validation, publication-readiness decision or novelty PASS.

