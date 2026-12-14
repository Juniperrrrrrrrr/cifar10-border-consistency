# 项目状态

更新日期：2026-12-14（Asia/Shanghai）

## 已验证完成

- 独立项目、ARIS安装与实际使用记录已建立。ARIS commit：676f77f0b4bb0d6e76a9188517f550d60fe4b1e6。
- 公开CIFAR-10归档官方MD5通过；45,000训练/5,000验证，索引及哈希清单完整；仅训练子集计算标准化统计。
- NumPy参考核验及26项PyTorch/协议/指标测试通过。
- 本地Apple MPS GPU完成四组×三种子，共12次正式训练，每次12epochs，测试前统一锁定。另有独立3批smoke与1轮pilot，不计正式结果。
- 正式训练合计2216.881秒（36.95分钟），648万原图、972万变换图呈现。
- 12模型最终测试完成，444万输入、144万B/R对，逐样本预测保存。
- 同seed四组初始化及12轮增强摘要完全匹配；科学训练源文件跨记录commit相同。
- 从预测重算全部表格与成本，干净Git快照无data/runs也可通过CPU核验、结果复算与LaTeX编译。
- 实测主比较（Pair-JS−Pair-CE，3seed mean±sample SD）：both-correct +0.5431±0.3305pp；disagreement -0.5783±0.0563pp。保留seed29 clean/E退步、same-wrong上升及条件反例。
- 英文论文已生成9页，作者Bing Zhao，无机构/学号；已去除造成大片留白的强制分页并平衡文末双栏。PDF：submission/paper.pdf。

## 正在收尾

- fresh最终数字/PDF审阅PASS（300项、112输入hash），13条文献16处引用全部KEEP；实际审阅与限制均有记录，语义判断为provisional，未声称跨模型家族认证或会议录用。
- 补充最终交付说明、提交号与导出核查记录。

## 唯一外部交付前提

用户已要求新建公开仓库；本机活跃账号Juniperrrrrrrrr已联网验证，独立公开仓库已实际创建。远端：https://github.com/Juniperrrrrrrrr/cifar10-border-consistency 。正在推送最终版本并验证匿名访问。

## 复现

在项目根目录及已验证Python环境运行：

```bash
bash scripts/reproduce_fast.sh
python scripts/build_evidence.py --runs-root results/runs
(cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex)
```

正式训练重跑：`python scripts/campaign.py --evaluate`；归档中断尝试并从原始初始化重启：增加`--restart-incomplete`。
