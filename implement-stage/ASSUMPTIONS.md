# Assumption Ledger

ASK mode: never

| ID | Under-determined decision | Chosen | Class | Source |
|---|---|---|---|---|
| A001 | ResNet shortcut | Original CIFAR option A: strided identity sampling and symmetric zero channel padding; all convolution padding is fixed at 1 | semantic | default |
| A002 | Normalization values | Population channel mean/std measured over only the 45,000 unaugmented training examples in float64; saved and reused by every group | semantic | default |
| A003 | Random augmentation implementation | NumPy SeedSequence([seed, epoch,2026]); fixed permutation and flip/shift arrays indexed by original ID, shared by all groups | semantic | default |
| A004 | Training budget on local hardware | 60 epochs remains requested default; select a uniformly reduced budget only after one training-only timing pilot, before any official test read | semantic | default |
| A005 | Main inference reproducibility | PyTorch float32, model.eval and no_grad; MPS training may have residual backend nondeterminism, recorded rather than promising bitwise replay | semantic | default |
| A006 | Artifact interface | configs JSON; checkpoints last.pt; compressed CSV per prediction with group/seed/original ID/label/shift/fill/class; metrics recomputed from these | interface | default |
| A007 | No added lambda study | Optional 0.25/4 sweep is excluded before test evaluation to prioritize all four groups and three paired seeds | semantic | default |
| A008 | Dataset loading | Official Python CIFAR archive via torchvision, validated checksum; test pickle is not deserialized until protocol lock | semantic | default |
