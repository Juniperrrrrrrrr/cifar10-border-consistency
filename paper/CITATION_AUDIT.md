# Citation Audit Report

Generated: 2026-12-14T11:05:42.880039Z
Substantive verdict: **PASS**. Assurance: **provisional**, review independence **unknown**.

The completed manuscript contains **13 cited entries** and **16 citation uses**. Each entry received a fresh isolated reviewer with live primary-source lookups. The coordinating auditor also read the full manuscript and independently checked primary sources. Only actually cited entries enter the verdict.

## Summary

| Verdict | Count |
|---|---:|
| KEEP | 13 |
| FIX | 0 |
| REPLACE | 0 |
| REMOVE | 0 |

## Required corrections

No required bibliography or citing-sentence corrections were identified.

## Evidence and assurance limits

- Tang and Shahnaz were checked against publisher metadata and public abstracts; subscription full text was not read. Their current claims remain at that evidence level.
- Kayhan has different CVF and IEEE/institutional pagination. Primary CVF indexed text confirms the existing start page; its last printed page was not directly retrieved. The discrepancy was not misreported as a mandatory correction.
- Islam’s accessible author preprint corroborates the statement; it is not asserted to be identical to the 2024 journal text. Other access limitations are retained in the raw entry records.
- Host spawn requests were gpt-6-astra: ultra for the first three entries, then xhigh under the parent’s regular-tier instruction. Actual runtime model and effort were not returned; independence is unknown and acceptance remains provisional.
- All manuscript, bibliography and context hashes are recorded in CITATION_AUDIT.json. The audit checks the final cited assertions, not the manuscript’s original empirical results. No bibliography/prose was changed by this audit.

## Current citation map

| Key | Verdict | Uses |
|---|---|---|
| `gavrikov2023interplay` | KEEP | sections/2_related_work.tex:16 |
| `he2016deep` | KEEP | sections/3_protocol.tex:29 |
| `hendrycks2020augmix` | KEEP | sections/1_introduction.tex:19, sections/2_related_work.tex:28 |
| `islam2024position` | KEEP | sections/2_related_work.tex:14 |
| `kayhan2020translation` | KEEP | sections/2_related_work.tex:13 |
| `krizhevsky2009learning` | KEEP | sections/3_protocol.tex:5, sections/A_appendix.tex:14 |
| `lin2023unveiling` | KEEP | sections/2_related_work.tex:15 |
| `pytorchPad` | KEEP | sections/3_protocol.tex:18 |
| `shahnaz2023resizing` | KEEP | sections/2_related_work.tex:6 |
| `tack2022consistency` | KEEP | sections/1_introduction.tex:19, sections/2_related_work.tex:29 |
| `tang2019impact` | KEEP | sections/2_related_work.tex:6 |
| `yang2023random` | KEEP | sections/2_related_work.tex:16 |
| `zhang2019making` | KEEP | sections/2_related_work.tex:22 |

## Raw per-entry reviews

The following blocks preserve the substantive reports written by the isolated reviewers. Public copies of the original reports and structured source records are in `citation_reviews/`, using project-relative paths. Local raw invocation traces remain under the JSON trace path.

## gavrikov2023interplay

# gavrikov2023interplay — KEEP

- **Existence:** Confirmed by the authors’ arXiv record and official code repository.
- **Metadata:** Paul Gavrikov and Janis Keuper, *On the Interplay of Convolutional Padding and Adversarial Robustness*, Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV) Workshops, 2023, pp. 3981–3990. These fields match `paper/references.bib:108–114` and the authors’ recommended BibTeX. The arXiv record also identifies acceptance at ICCV-W 2023 BRAVO. The bibliography PDF URL follows the same CVF paper identity linked by the authors, but its target could not be opened by the browser tool.
- **Actual use:** `paper/sections/2_related_work.tex:16` — “Gavrikov and Keuper … study convolutional padding and adversarial robustness”. **SUPPORTS.** The abstract explicitly describes analyzing how padding modes, including no padding, affect adversarial robustness. This is sufficient for the sentence’s limited topic-level claim. The Yang clause is a separate citation and was not reviewed.
- **Required fixes:** None.
- **Limitations:** Claim assessment uses the arXiv abstract, corroborated by the official repository abstract. No full paper was inspected; both CVF HTML and PDF returned access errors. Pagination is confirmed by the authors’ official BibTeX rather than an opened publisher PDF. No broader findings are inferred.

Primary sources: [arXiv abstract and author metadata](https://arxiv.org/abs/2308.06612); [authors’ official repository, abstract, and recommended BibTeX](https://github.com/paulgavrikov/padding_robustness). Publisher target attempted: [CVF paper page](https://openaccess.thecvf.com/content/ICCV2023W/BRAVO/html/Gavrikov_On_the_Interplay_of_Convolutional_Padding_and_Adversarial_Robustness_ICCVW_2023_paper.html).

Review completed: true. Requested model: `gpt-6-astra`; requested effort: `xhigh`; runtime model/effort: null; review independence: unknown; acceptance status: provisional. Only this citation entry and its actual manuscript use were evaluated; no other citation reviews were consulted. No manuscript or bibliography edits.

## he2016deep

# he2016deep — KEEP

- **Existence and metadata:** Confirmed. Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun, *Deep Residual Learning for Image Recognition*, CVPR 2016, pp. 770–778; DOI `10.1109/CVPR.2016.90`. All populated bibliography fields agree with the [CVF proceedings record](https://www.cv-foundation.org/openaccess/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html) and [IEEE publisher record](https://doi.org/10.1109/CVPR.2016.90).
- **Actual use:** `paper/sections/3_protocol.tex:29` — **SUPPORTS**. The citation identifies CIFAR ResNet-20 with a 3×3 stem, three stages of three basic blocks, widths 16/32/64, global average pooling, and a linear classifier. [Author full text, §4.2, p. 7](https://arxiv.org/pdf/1512.03385) specifies this architecture as 6n+2 weighted layers, with paired convolutions forming blocks; n=3 gives the stated 20-layer model.
- **Required fixes:** None.
- **Limitations:** The CVF PDF retrieval failed; full author preprint text was accessible, so this is not an abstract-only review. The source establishes the architecture, not the manuscript's assertion that every experimental run actually used it. Adjacent uncited implementation details were outside the cited sentence's scope. No manuscript or bibliography edits; no other citation reviews consulted.
- **Review record:** requested_model=`gpt-6-astra`; requested_effort=`xhigh`; runtime_model=null; runtime_effort=null; review_independence=`unknown`; acceptance_status=`provisional`; review_completed=true.

## hendrycks2020augmix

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

## islam2024position

# islam2024position — KEEP

- **Existence / metadata:** Verified against the [publisher record](https://link.springer.com/article/10.1007/s11263-024-02069-9). The title, all five authors and their order, IJCV, 2024, volume 132, pages 3889–3910, DOI `10.1007/s11263-024-02069-9`, and URL match `paper/references.bib:86`. No required correction.
- **Actual use:** `paper/sections/2_related_work.tex:14` says Islam et al. examine position, padding, and predictions, including canvas values and distance to boundaries. **SUPPORTS.** The publisher abstract explicitly covers boundary-distance analysis, and its public appendix §1.7 discusses two canvas settings. The [author preprint](https://arxiv.org/html/2101.12322v1), introduction/Fig. 2, explicitly describes canvas-value selection and location-based analysis. This supports the modest descriptive sentence without implying that this paper establishes the current manuscript's results.
- **Limits:** The publisher's main text is subscription restricted; its metadata, abstract, and public appendix were accessible. The full author preprint is from 2021, so it is corroborating evidence rather than a claim of identity with the final 2024 text. No other citation review was consulted; only this entry was evaluated.
- **Required fixes:** None.
- **Provenance:** requested_model `gpt-6-astra`; requested_effort `xhigh`; runtime_model `null`; runtime_effort `null`; review_independence `unknown`; acceptance_status `provisional`; review_completed `true`.

## kayhan2020translation

# kayhan2020translation — KEEP

Existence verified. Authors, title, CVPR 2020 venue, year and [arXiv URL](https://arxiv.org/abs/2003.07064) match. Required fixes: **none**.

## Metadata

The entry uses pages **14274–14285**. Independently retrieved indexed text of the [primary CVF PDF](https://openaccess.thecvf.com/content_CVPR_2020/papers/Kayhan_On_Translation_Invariance_in_CNNs_Convolutional_Layers_Can_Exploit_Absolute_CVPR_2020_paper.pdf#page=1) prints **14274** on page 1 and **14275** on page 2. The [TU Delft final-publication record](https://repository.tudelft.nl/record/uuid:a2d03dab-201b-472e-b69e-32004ba54a3d) instead gives **14262–14273**, DOI **10.1109/CVPR42600.2020.01428**. These reflect different publication pagination; do not automatically replace CVF pages with IEEE pages. The final CVF page was not independently retrieved, so the terminal page remains a verification limit rather than an established error.

## Actual use

`paper/sections/2_related_work.tex:13` — **SUPPORTS**: “Kayhan and van Gemert show how convolutional boundaries can provide absolute spatial information.” The [full text](https://arxiv.org/pdf/2003.07064), introduction and section 3 (PDF pp. 1–3), explains location encoding through boundary effects. Section 3 explicitly includes feature maps. No manuscript wording change is required.

## Limits and provenance

Direct CVF/DOI fetches failed; indexed primary CVF text was accessible through search. Full arXiv text was accessible and has 12 pages; this is not an abstract-only review. Its internal numbering does not establish conference pagination. No other citation reviews were read. A coordinating-agent CVF URL lead was independently checked. No manuscript/bibliography edits were made.

- review_completed: true
- requested_model: gpt-6-astra
- requested_effort: xhigh
- runtime_model: null
- runtime_effort: null
- review_independence: unknown
- acceptance_status: provisional

## krizhevsky2009learning

# krizhevsky2009learning — KEEP

Existence confirmed. The [official CIFAR page](https://cave.cs.toronto.edu/kriz/cifar.html) identifies Alex Krizhevsky’s *Learning Multiple Layers of Features from Tiny Images* (2009), links it, and instructs dataset users to cite it. The [author homepage](https://cave.cs.toronto.edu/kriz/index.html) independently lists the same work under MSc thesis.

Metadata match: sole author Alex Krizhevsky; exact title and year as entered. University of Toronto is corroborated by the author’s [2012 ImageNet paper, reference 12](https://cave.cs.toronto.edu/kriz/imagenet_classification_with_deep_convolutional.pdf#page=9). The dataset page calls the work a technical report, so the existing `@techreport` form is defensible despite the thesis description on the author homepage. No mandatory metadata correction found.

| Actual use | Verdict | Evidence |
| --- | --- | --- |
| `paper/sections/3_protocol.tex:5` — CIFAR-10 has 32×32 RGB images and ten classes | SUPPORTS | Official dataset description gives dimensions/classes; the layout section specifies RGB channels. Its requested citation is this report. Actual experimental use remains an author-reported procedure. |
| `paper/sections/A_appendix.tex:14` — CIFAR-10 is available at its official dataset page | SUPPORTS | The linked official page supplies dataset download links and requests the report citation. |

Required fixes: none. No manuscript or bibliography files changed.

Limitations: the [2009 PDF](https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf) was inaccessible through browsing at both its original and redirected official URLs; a local download failed DNS resolution. Full report text was not inspected. The complete official dataset page and author homepage were available, so this is not an abstract-only assessment. Download archives and local data provenance were not audited; scope was limited to the two cited sentences. No other citation reviews were consulted.

Provenance: requested_model `gpt-6-astra`; requested_effort `xhigh`; runtime_model `null`; runtime_effort `null`; review_independence `unknown`; acceptance_status `provisional`; review_completed `true`.

## lin2023unveiling

# lin2023unveiling — KEEP

- **Existence:** Confirmed in the official PMLR proceedings.
- **Metadata:** All supplied fields in `paper/references.bib:97–106` match the publisher record: Chieh Hubert Lin, Hung-Yu Tseng, Hsin-Ying Lee, Maneesh Kumar Singh, and Ming-Hsuan Yang; *Unveiling The Mask of Position-Information Pattern Through the Mist of Image Features*; Proceedings of the 40th International Conference on Machine Learning; Proceedings of Machine Learning Research, volume 202, pages 21204–21222, 2023; correct URL. The publisher lists additional optional fields; their omission is not an error.
- **Use:** `paper/sections/2_related_work.tex:15` — “Lin et al. further analyze position-information patterns associated with padding.” **SUPPORTS.** The official abstract defines Position-information Pattern from Padding (PPP) and describes experiments investigating its properties and formation. This directly supports the manuscript's generic statement.
- **Required fixes:** None.
- **Source:** [Official PMLR record, abstract, and BibTeX](https://proceedings.mlr.press/v202/lin23k.html).
- **Limitations:** Reviewed the publisher metadata and abstract, which resolve this narrow claim; did not review the full paper or assess stronger claims about particular padding schemes, mechanisms, or outcomes. No other citation reviews consulted. No manuscript or bibliography edits.
- **Review completed:** true. Requested model: `gpt-6-astra`; requested effort: `xhigh`; runtime model: null; runtime effort: null; review independence: `unknown`; acceptance status: `provisional`.

## pytorchPad

# pytorchPad — KEEP

Review completed: true. Acceptance: provisional. Requested model/effort: gpt-6-astra / xhigh. Runtime model/effort: null / null. Review independence: unknown.

The cited official API page exists. Its heading is `torch.nn.functional.pad`, its footer credits PyTorch Contributors, and the bibliography URL is correct. The title's added “Documentation” is an accurate description. No publication date is displayed: `year = {2026}` is acceptable here only as the access-year convention, accompanied by the explicit “Accessed 14 December 2026” note; it is not a verified release/publication year.

The sole actual use is `paper/sections/3_protocol.tex:18`: reflection excludes repetition of the boundary pixel, whereas replication repeats it. Verdict: **SUPPORTS**. The [functional.pad documentation](https://docs.pytorch.org/docs/main/generated/torch.nn.functional.pad.html) lists both modes and explicitly directs readers to the corresponding module examples. The [ReflectionPad2d example](https://docs.pytorch.org/docs/main/generated/torch.nn.ReflectionPad2d.html) extends a row containing 0, 1, 2 by mirroring its interior without duplicating the edge at the join. The [ReplicationPad2d example](https://docs.pytorch.org/docs/main/generated/torch.nn.ReplicationPad2d.html) extends that row by copying its two endpoint values. Together these directly establish the exact distinction asserted in the manuscript.

Required fixes: none. Optional bibliographic improvement: use a version-pinned documentation URL or an archived snapshot for reproducibility; if the bibliography treats `year` strictly as publication year, use an undated entry while retaining the access date.

Limitations: this is live `main` documentation, with no separately stated publication date. Full API descriptions and examples were accessible; this was not an abstract-only review. Scope was limited to this entry and its actual cited sentence. No other citation reviews were consulted; no manuscript or bibliography files were edited.

## shahnaz2023resizing

# shahnaz2023resizing

结论：**KEEP**。核查完成；无必要修正。验收状态：provisional。

- 存在性：独立打开并核对了 [Springer 出版社原始页面](https://link.springer.com/chapter/10.1007/978-981-19-0105-8_6)。
- 元数据：作者、完整题名、会议论文集、系列、卷 404、页 51–62、DOI 和 URL 与 `paper/references.bib:63–74` 一致。出版者 Springer 正确；地点 Singapore 未列不构成错误。
- 年份：出版社推荐引用年份为 **2023**；首次上线为 **2022-06-28**，现有年份及说明均准确。
- 正文用途：`paper/sections/2_related_work.tex:6` 的 “Shahnaz and Mollah consider resizing and padding in classification preprocessing.” 判定 **SUPPORTS**。摘要明确介绍图像分类预处理中的缩放及填充实证研究，足以支持这一概括。
- 范围限制：仅阅读出版社题头、摘要和引用元数据，未读取订阅全文；未对具体实验、数值或方法细节作出背书。仅核查指定条目与正文用途，未读取其他核查记录。
- 运行信息：requested_model=`gpt-6-astra`；requested_effort=`xhigh`；actual_model=null；actual_effort=null；independence=unknown；review_completed=true。没有可验证的实际模型或强度信息，因此验收暂定。

核查日期：2026-12-14。未改动正文或 BibTeX。

## tack2022consistency

# Tack 引用核查 — tack2022consistency

结论：**KEEP**。文献真实，书目无实质错误；两处引用均为 **SUPPORTS**。未改正文或 BibTeX。

## 实际检查范围

- `paper/references.bib:51–61`；作者顺序、题名、2022、36(8)、8414–8422、DOI 与官方 PDF、作者机构记录和出版方期次索引相符。机构记录采用更完整的会议系列名，非元数据冲突。
- 已筛选读取 `paper/.aris/citation-audit/contexts.json`，并读取两个实际 LaTeX 章节及 `paper/sections/3_protocol.tex:47–62` 的目标定义。
- contexts.json 的 17、30 是旧定位；实际引用为下表 19、29。

| 实际位置 | 引用判定 | 证据与边界 |
|---|---|---|
| `paper/sections/1_introduction.tex:19`（上下文 18–23） | SUPPORTS | PDF 8416–8417 页 Eq. (4)、Eq. (6) 和最终目标直接支持两视图监督损失加 JS 的代数先例；下一句已说明本文不进行对抗攻击。 |
| `paper/sections/2_related_work.tex:29`（上下文 27–33） | SUPPORTS | PDF 8417 页确实平均两个增强对抗视图的监督项并加 JS；8416 页定义温度缩放。正文下一句区分普通 softmax 与无对抗内层最大化。 |

两处被核查原句及完整元数据逐项值保存在同名 JSON 中。Tack 的实验温度为 0.5，其结果不直接证明本文的填充对、匹配随机种子、批归一化或复制填充迁移效果；当前引用并未作这类归因。

## 具体处理

必需正文/BibTeX 修复：无。可选精确化：在 related_work 第 29 行的 `two-view JS` 前加 `temperature-scaled`。刷新 contexts.json 的两个行号。

## 来源与实际取回

1. [AAAI 官方全文 PDF](https://cdn.aaai.org/ojs/20817/20817-13-24830-1-2-20220628.pdf)：成功读取九页全文，核对 8414、8416、8417 页；公式页截图调用返回成功，但未得到独立可查看的栅格输出，不据此声称完成视觉核验。
2. [KAIST 作者机构记录](https://pure.kaist.ac.kr/en/publications/consistency-regularization-for-adversarial-robustness/)：成功打开，核对作者、题名、页码、年份、卷号、DOI。
3. [AAAI 卷 36 期 8 索引](https://new.aaai.org/Library/AAAI/aaai22-issue08.php)：出版方搜索结果显示期次及该文作者、页码；直接打开失败。
4. [AAAI 文章页](https://ojs.aaai.org/index.php/AAAI/article/view/20817) 被 BotStopper 拦截；DOI resolver 和 Crossref API 的 web 打开失败。未把这些失败当作验证。

## 完成与限制

仅核查本条引用，无代码复现、全稿审读或其他审查结论输入。实际运行模型和 effort 无报告，均记为 null；请求值 gpt-6-astra / ultra 不等于已验证身份。acceptance=provisional；independence=unknown。已完成实际来源检索和两处用途核查，完成时间 2026-12-14 08:48:10 UTC。

## tang2019impact

# tang2019impact — KEEP (provisional)

The reference exists, and no bibliographic correction or manuscript change is required. The publisher confirms Hongxiang Tang, Alessandro Ortis, and Sebastiano Battiato; the recorded title; ICIAP 2019; Lecture Notes in Computer Science volume 11752; pages 337–344; Springer; the year 2019; and DOI `10.1007/978-3-030-30645-8_31`. The URL in `paper/references.bib:38–49` resolves to the corresponding chapter. “Springer” is an acceptable shortened publisher field; adding the location Cham is optional.

The only citation occurrence in `paper/sections/*.tex` is `paper/sections/2_related_work.tex:6`: “Tang et al. … study padding inputs for pretrained image classifiers.” Verdict: **SUPPORTS**. The publisher abstract describes image preprocessing through padding for pretrained CNN classification and changing inputs without retraining. This directly supports the deliberately broad attribution and its input-preprocessing context in line 5. [Publisher chapter, abstract and citation metadata](https://link.springer.com/chapter/10.1007/978-3-030-30645-8_31).

The surrounding manuscript distinguishes its own setup: fixed size and surviving pixels at a specified translation, training from scratch, and paired correctness across two fills. Those statements describe the present study; they do not attribute those experimental conditions to Tang et al. No unsupported result magnitude, particular fill rule, paired-consistency objective, robustness guarantee, or internal convolution-padding experiment is credited to this reference. The modest wording should be retained.

Evidence is limited to the publicly accessible publisher abstract and bibliographic page, which labels the chapter as subscription content. Full text was not accessed. The existing abstract-level claim is sufficiently resolved without asserting knowledge of methods, datasets, implementation details, or experimental tables beyond that evidence. No other audit outputs were consulted, and neither manuscript nor bibliography was edited.

Review completed: true. Requested model/effort: `gpt-6-astra` / `ultra`; actual reviewer model and reasoning effort: unverified (`null`). Review independence: `unknown`. Acceptance status: `provisional`. Required fixes: none.

## yang2023random

# yang2023random — KEEP

Existence and bibliographic metadata match the [publisher record](https://link.springer.com/chapter/10.1007/978-981-99-8696-5_1), including chapter author order and the documented 2024 citation year / 2023 online date distinction.

Use: `paper/sections/2_related_work.tex:16`, “Yang et al. randomize feature-map padding.” **SUPPORTS**: the publisher and [preprint abstracts](https://arxiv.org/abs/2302.08682) describe random placement of zero padding on feature-map borders.

Required fixes: none. Only abstracts and metadata were inspected; full chapter text was not accessed. No broader claims evaluated. Manuscript and bibliography unchanged.

Review completed: true. Requested model/effort: gpt-6-astra / xhigh. Runtime model/effort: null / null. Review independence: unknown. Acceptance status: provisional.

## zhang2019making

# zhang2019making — KEEP

Existence verified from the [official PMLR record](https://proceedings.mlr.press/v97/zhang19a.html) and [published full text](https://proceedings.mlr.press/v97/zhang19a/zhang19a.pdf).

Metadata matches every field in the local entry: Richard Zhang; *Making Convolutional Networks Shift-Invariant Again*; Proceedings of the 36th International Conference on Machine Learning; Proceedings of Machine Learning Research 97:7324–7334 (2019); official URL correct. Optional editor/month/publisher fields are not required fixes.

Actual use: `paper/sections/2_related_work.tex:22` — “Zhang studies aliasing from downsampling and uses low-pass filtering to improve shift behavior.” **SUPPORTS.** Section 1 explains the aliasing problem, and section 3.2 places low-pass filtering before subsampling to improve shift-equivariance. This directly supports the sentence’s qualitative claim.

Required fixes: none. Manuscript and bibliography were not edited.

Limitations: full text accessible; review limited to this entry and its one actual citation use. No other citation reviews consulted.

Review completed: true. Requested model: `gpt-6-astra`; requested effort: `xhigh`; runtime model: null; runtime effort: null; review independence: unknown; acceptance status: provisional.

Public export: the byte-identical extracted contexts are retained at `citation_reviews/contexts.txt`; input paths resolve relative to `paper/`. Original raw reports remain in local ignored traces. All11 input hashes reverified; substantive verdicts unchanged.
