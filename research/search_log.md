# 公开文献检索与 ARIS 查新记录

日期：2026-12-14，Asia/Shanghai。仅使用任务书、公开网页及本项目安装的 ARIS 技能；未读取项目外个人研究资料。

## 实际应用的 ARIS 技能

- 技能：`.agents/skills/novelty-check/SKILL.md`，安装源 commit `676f77f0b4bb0d6e76a9188517f550d60fe4b1e6`。
- 实际阅读：该技能、`shared-references/reviewer-backends.md`、`review-tracing.md`、`integration-contract.md` 的 helper 解析要求。
- 输入：任务书的输入 B/R/E 定义、Pair-CE 与 Pair-JS 主要比较、固定卷积填充、CIFAR-10 与未见模式迁移目标。
- 实际执行 Phase A：提取“只改变输入空白边缘”“JS 对同样两视图 CE 的增量”“未训练过的 E 迁移”三个问题；转成可证伪假设。
- 实际执行 Phase B：通过可用 web 工具进行多查询、年份限定、官方会议/出版者/作者预印本核验，读取直接相关文献摘要及可用全文相关工作。
- 实际执行 Phase D：生成 `research/related_work.md` 与 `paper/references.bib`；仅给执行者初步定位，不冒充审稿结论。
- reviewer helper 由安装清单 `repo_root` 解析，实际运行 `reviewer_route.py --project "$PWD" --host codex --tier regular`；原始输出：`{"backend":"codex","host":"codex","source":"host-default","model":"gpt-6-astra","effort":"xhigh","transport":"native","fresh_tool":"spawn_agent","continuation_tool":"send_input"}`。
- Phase C：本文档生成时 root、core、evaluation、literature 四个槽均在运行，尚未调用独立 reviewer；状态 **REVIEW_UNAVAILABLE（当前并发槽占用）/未完成**。没有虚构 reviewer 身份、回复、分数或 PASS。执行者的 5/10 与 PROCEED WITH CAUTION 仅为初步判断。
- 采纳与调整：限定为受控复现/扩展；注明 JS 来自既有一致性训练；不能据此主张解决平移不变性或解释网络内部机制；加入直接研究输入预处理的 Tang 2019，避免“首次研究补边”的错误表述。

## 查询词（实际发出）

### 输入补边的受控效应

1. `input image padding translation classification black reflect padding consistency regularization`
2. `CNN padding boundary effects position information input image reflection padding classification`
3. `image classification translated images black reflection replicated borders paired controlled study 2024 2025 2026`
4. `CNN padding mode sensitivity translation CIFAR-10 border consistency loss`
5. `"input padding" "translation" classification consistency black reflection 2024 2025 2026`
6. `CIFAR-10 input fill black reflection replication robustness border augmentation consistency`

### 一致性损失与主消融

1. `"border" "padding" "Jensen-Shannon" classification`
2. `prediction consistency Jensen Shannon image classification AugMix border augmentation paired views`
3. `image padding consistency regularization unseen padding modes black reflection replicate`
4. `site:arxiv.org/abs after:2026-06-14 "border" "consistency" classification`

### 未见补边模式与近期检索

1. `site:arxiv.org/abs "replicate" "reflect" "consistency" classification`
2. `"padding" "unseen" "classification" reflect`
3. `site:arxiv.org 2026 "padding" "classification" "translation"`
4. `site:arxiv.org/abs after:2026-06-14 "padding" "translation" image classification`
5. `site:iclr.cc 2026 "padding" "translation"`
6. `site:iclr.cc/virtual/2026 "padding" "convolution"`
7. `site:iclr.cc/virtual/2025 "padding" "translation"`
8. `site:iclr.cc 2025 "padding" "invariance"`
9. `site:proceedings.mlr.press 2025 "translation" "padding"`
10. `site:proceedings.mlr.press 2026 "padding" "image"`
11. `site:proceedings.neurips.cc 2025 "padding" "translation"`

### 元数据追查

- `"Position, Padding and Predictions" "2024" IJCV`
- `"AugMix" "ICLR 2020" site:iclr.cc`
- `"Deep Residual Learning for Image Recognition" "CVPR" "2016" He Zhang Ren Sun official`
- `site:cv-foundation.org "Deep Residual Learning for Image Recognition"`
- `"Random Padding Data Augmentation" venue`
- `"Mind the Pad" ICLR 2021 official`
- `site:openaccess.thecvf.com "On the Interplay of Convolutional Padding and Adversarial Robustness"`
- `"The Impact of Padding on Image Classification" authors`
- `"On the Interplay of Convolutional Padding and Adversarial Robustness" "Paul" "3981"`

## 核验与访问范围

正文与参考库逐条记录题名、作者、年份、venue 和来源 URL。CIFAR/torchvision/PyTorch 以官方文档为准；Zhang、Lin、Kuang 以 PMLR 为准；ResNet 以 CVF 和作者预印本为准；Kayhan 以作者预印本（标注 CVPR 2020）及全文为准；AugMix 以作者全文及 ICLR 官方 2020 列表为准；Islam 以 Springer 正式出版元数据和公开预印本为准；Yang 与 Tang 以 Springer 元数据及摘要为准；Gavrikov 以 CVF PDF 和作者官方仓库为准。

部分 CVF HTML/PDF 直接 open 报 internal error，改用作者预印本及官方搜索结果；ResNet 的 `cv-foundation.org` 官方镜像可读。OpenReview 页面要求 browser verification，未绕过；ICLR 2025/2026 部分 virtual 页面被 robots 屏蔽。Springer 全文订阅内容未读取，Tang 2019 只核验摘要及元数据，不能据此声称已排除其全文中的全部同类实验。

近期六个月检索找到并核对 ICML 2026 Kuang 等与 2026-12-03 Fu 等预印本；后者无已核实的正式 venue，参考库仅列 preprint。NeurIPS 2025 结果出现用于帧事件跟踪的 SpikeFET（不同任务），ICML 2026 结果出现视觉 tokenizer 推断研究（不同问题），不作为本项目效果证据。未发现完全相同的已核实协议不等于证明首创。

## 关键书目修正

1. ResNet：arXiv 是 2015，正式 CVPR 是 2016。
2. AugMix：arXiv 首版是 2019，ICLR 是 2020。
3. Islam 等：arXiv 首版是 2021，IJCV 正式出版是 2024-04-24，卷 132，页 3889–3910，不能写 IJCV 2021。
4. Yang 等：正式 AusDM 2023 的作者顺序以出版者为准，Wei Bao 在 Dong Yuan 之前，与 arXiv 显示顺序不同。
5. Gavrikov 等：按 CVF/作者正式仓库保留 pp. 3981–3990；聚合站点曾显示另一页码，未采用。

## 尚需完成

新鲜上下文 reviewer 的查新验证，以及 Tang 2019 可访问全文范围核对仍未完成。即使以后通过同家族 reviewer，也只能记录 provisional，不能声称获得不同模型家族的独立接受。训练结果尚不在此子任务范围内，本文档没有填入任何项目效果数值。
