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

## 最终交付完成

- 数字/PDF审阅PASS：300项记录、112个原始输入hash；所有9页均实际查看。
- 13条文献、16处引用全部KEEP，26份逐条审阅记录和公开primary输入均保留。所有模型语义判断仍为provisional，不冒充会议录用或跨家族独立认证。
- 用户授权公开仓库已创建并推送： https://github.com/Juniperrrrrrrrr/cifar10-border-consistency
- 不携带GitHub凭据的仓库页、PDF页和PDF内容API均返回HTTP200；远端PDF逐字节等于本地交付文件，老师无需仓库邀请即可访问。
- 完整源码/论文可复现快照：4a64549115e48bd33241c8d7c96c3ad3b39b2a98。最终提交说明见submission/README.md。
- 没有剩余实验、论文、引用、代码或访问权限阻塞。作者只需理解并核对课程的最终提交要求。

## 复现

在项目根目录及已验证Python环境运行：

```bash
bash scripts/reproduce_fast.sh
python scripts/build_evidence.py --runs-root results/runs
(cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex)
```

正式训练重跑：`python scripts/campaign.py --evaluate`；归档中断尝试并从原始初始化重启：增加`--restart-incomplete`。
