# Assumption Ledger

ASK mode: never

| ID | Under-determined decision | Chosen | Class | Source |
|---|---|---|---|---|
| A001 | ResNet shortcut | Original CIFAR option A: strided identity sampling and symmetric zero channel padding; all convolution padding is fixed at 1 | semantic | default |
| A002 | Normalization values | Population channel mean/std measured over only the 45,000 unaugmented training examples in float64; saved and reused by every group | semantic | default |
| A003 | Random augmentation implementation | NumPy SeedSequence([seed, epoch,2026]); fixed permutation and flip/shift arrays indexed by original ID, shared by all groups | semantic | default |
| A004 | Training budget on local hardware | 60 epochs remains requested default; select a uniformly reduced budget only after one training-only timing pilot, before any official test read | semantic | default |
| A005 | Main inference reproducibility | PyTorch float32, model.eval and no_grad; MPS training may have residual backend nondeterminism, recorded rather than promising bitwise replay | semantic | default |
| A006 | Artifact interface | configs JSON; checkpoints last.pt; compressed CSV per prediction with group/seed/original ID/label/shift/fill/class; metrics recomputed from these plus required final-test evaluation JSON provenance sidecar | interface | default |
| A007 | No added lambda study | Optional 0.25/4 sweep is excluded before test evaluation to prioritize all four groups and three paired seeds | semantic | default |
| A008 | Dataset loading | Official Python CIFAR archive via torchvision, validated checksum; test pickle is not deserialized until protocol lock | semantic | default |

| A009 | Initialization specifics | Conv Kaiming normal fan_out, BN1/0, classifier default initialization; protocol already declared this before training, ledger row added by sweep | semantic | sweep |
| A010 | Weight decay parameter groups | Apply specified .0005 to all parameters, including BatchNorm and bias, same in every group | semantic | sweep |
| A011 | Training cost interval | Training loop timing excludes dataset load/device preloading/model construction; includes per-epoch logging and final-state checkpoint writes. MPS sampled allocated bytes includes resident data | semantic | sweep |
| A012 | Interrupted runs | Campaign refuses ambiguous reuse; --restart-incomplete archives incomplete attempt and restarts that run from original initialization, never presents a partial run as final | interface | sweep |

| A013 | Decimal half-way display values | Generated result tables/macros use decimal ROUND_HALF_UP to two places from exported values; underlying CSV/statistical calculations unchanged | interface | sweep |
