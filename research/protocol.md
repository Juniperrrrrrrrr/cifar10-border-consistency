# 输入补边配对实验协议

日期：2026-12-14。状态：方案预登记；训练总轮数待训练集一轮测速后锁定，测试 pickle 尚未载入。

## 问题、假设与证据

主要问题：在相同原图、位移和有效像素条件下，加入 JS 项是否使模型在 B/R 下更常同时答对？主要比较 Pair-JS − Pair-CE；次要检查 E 的迁移与 clean 准确率。无预设改善方向。主要质量指标 both-correct；disagreement 为同时报告的稳定性指标。若改判下降、共同答对下降，仅支持预测趋同。两项均改善仍不能推广到其它主干、数据或真实移动。

反主张：效果仅来自双倍训练输入。通过 Pair-CE 与 Pair-JS 相同拼接前向、初始化、数据顺序、增强和优化器隔离该因素。单分支 Black、Reflect 是训练策略参考，额外报告计算成本。

## 数据与模型

- 公开 CIFAR-10，官方训练集每类选 500 验证，划分 seed2026。45,000 训练、5,000 验证。原始索引、像素和标签 SHA256 清单与整体摘要留存。仅训练子集计算原始像素 population mean/std。
- CIFAR ResNet-20，3×3首层，16/32/64，每阶段3基本块，全局平均池化。Option A identity捷径，stride2空间抽取和对称补零通道。卷积均固定 zero padding1；不得通过输入组改变内部填充。卷积 Kaiming fan_out，BN weight1/bias0；分类层采用 PyTorch 默认初始化。
- float32 RGB先除255，水平翻转概率.5，共享从80非零[-4,4]²位移均匀采样。向右/下为正。B=constant0，R=reflect（不重复临边像素），E=replicate（训练从不使用）。四边pad4，crop起点4-dy,4-dx。变换后才标准化。
- 训练 seed17、29、43。每一 seed/epoch 由 NumPy SeedSequence([seed,epoch,2026])生成完整原图排列、按原图ID的flip和shift，每轮记录哈希。权重初始化逐字节摘要。Pair两组必须完全匹配。

## 优化与预算

SGD momentum.9、weight_decay.0005、初始lr.1、余弦衰减；batch128原图，双分支拼为256单次前向。最终epoch检查点。Pair-CE lambda0，Pair-JS lambda1。JS以float32稳定对数概率计算，类维求和、样本均值；两分支和mixture均不断梯度。CE、JS分别记录。

拟定范围：四组×三种子，12次正式训练；默认60epochs，依据本地Apple GPU完整训练epoch测速在首次测试读取前统一调整。可选lambda .25/4不纳入此轮。smoke三批和pilot一轮单独目录保存且不作为正式数据。不得因测试成绩调整轮数、lambda或重新选checkpoint。

## 阶段和决策

1. CPU参考及PyTorch对照：全部81位移、3模式、有效像素、符号、JS性质、双向梯度、lambda0。
2. 真实训练集三批smoke；一完整epoch Pair-CE pilot估时。非有限loss中止，修复另记失败运行。
3. 写入 `research/protocol_lock.json` 和12个固定config，记录预算依据；锁定后正式跑seed17四组，再29和43。
4. 所有运行完成后，在eval/no_grad下作一次预登记完整测试。每图clean+12位移×B/R/E，共37输入，370,000/模型，120,000 B/R对。保存CSV逐项预测，不储存变换图。验证读入不用于选checkpoint。
5. 从预测独立汇总；先列逐seed再mean/sample SD，Pair-JS−Pair-CE逐seed百分点差、mean与sample SD。不将12位移当成12个独立图像样本；不作伪重复显著性检验。

## 指标与案例

全部图×位移等权。disagreement + both-correct + same-wrong 必须=1。报告clean、B/R/E准确率、按幅度1/2/4与方向的结果。主表三seed均值与样本SD，训练秒数、每轮时间、原图数与变换图数。MPS无可用硬件峰值计数器：每步forward和backward后采样allocator allocated bytes，写明“observed allocated-memory peak”，不冒充精确硬件峰值。

图1采用真实CIFAR测试图original ID0、预定dx4/dy0，展示clean/B/R/E和新增边缘。图3固定seed17、幅度4、按(original_id,direction)排序选以下每类首2项：Pair-JS共同正确而Pair-CE非共同正确；反向失败；Pair-JS同错（含或不含CE改判）。没有案例时明确注明，不改条件找好看例子。

## 退出与解释规则

所有结果保持正负方向，训练不足明确作为限制。验证环境或依赖不通时保存精确恢复命令。论文仅引用真实日志与CSV，引用他人数字不能混入本项目表。ARIS同族审阅结果一律provisional；外部审稿未调用则注明未完成。

## 实现复核后澄清（测试读取前）
weight decay作用于全部参数，包含BN和bias。训练seconds排除数据读取、预加载和模型初始化，包含每轮日志与检查点写入；MPS采样内存包含常驻训练数据。中断运行须用--restart-incomplete归档旧尝试，再从原始初始化重跑；不将部分运行混入正式结果。

## 已锁定预算
训练集完整Pair-CE测速一轮 21.741秒（试验不计正式结果）。60轮×12次保守估计约4.35GPU小时；本地单Apple GPU课程实验预算约1GPU小时，正式统一12epochs、12次，保守估计约52分钟，单输入组预计更快。保留全部三种子与四组，不做额外lambda。测试pickle此前未载入。结果定位为短预算探索，不能代表60轮收敛性能。机器可读锁见protocol_lock.json。

署名：用户明确要求 Anonymous，不填写姓名、学号、机构。

2026-12-14 用户后续署名修订：原Anonymous要求替换为Bing Zhao，不展示机构、学号。排版减少留白；不改变实验方案。审阅追加的direction×magnitude完整36格只作post-hoc描述，不属于原预登记主分析，不调参、不重选案例。
