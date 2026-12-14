# 实验跟踪

| Run ID | 阶段 | 用途 | Split | 状态 |
|---|---|---|---|---|
| reference | sanity | NumPy合成CPU核验 | synthetic | passed |
| torch-core | sanity | PyTorch全变换与loss对照 | synthetic | implementing |
| smoke-pair-js-s17 | sanity | 真实数据三批 | train | pending |
| pilot-pair-ce-s17-e1 | timing | 完整一epoch测速，不计正式 | train | pending |
| black-s17/reflect-s17/pair-ce-s17/pair-js-s17 | main | 四组流程 | train→locked test | pending |
| black-s29/reflect-s29/pair-ce-s29/pair-js-s29 | repeat | 配对重复 | train→locked test | pending |
| black-s43/reflect-s43/pair-ce-s43/pair-js-s43 | repeat | 配对重复 | train→locked test | pending |
