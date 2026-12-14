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
