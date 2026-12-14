# Paper Claim Audit Report

Date: 2026-12-14T10:38:43.260762+00:00

**Overall verdict: PASS.** PASS: 300 explicit claim/cell records reconcile; all 12 runs, seed SDs, direction/magnitude reversals, units and scope match the retained evidence. Same-family semantic assurance remains provisional.

Auditor: fresh native Codex sub-agent `/root/paper_final_audit`; host-configured GPT-6-Astra / ultra. Runtime identity is unavailable, so semantic assurance remains **same-family / provisional**. No earlier review or executor narrative was used.

## Scope and result

300 explicit records: rounding_ok=203, exact_match=97. Zero number/config/aggregation/scope mismatches. Each mean±SD cell is one record containing both values; reused headline macros are audited once and cover their repeated prose appearances.

All 12 formal runs are represented. Means and sample SDs were independently recomputed from the complete three-seed sets. Pair differences were recomputed within seed; registered direction/magnitude summaries were cross-checked against the absolute tables and all 36 post-hoc cells. All nine final PDF pages were actually viewed.

The headline effect is +0.5430555556 pp both-correct and −0.5783333333 pp disagreement. Same-wrong rises +0.03527777778 pp. Seed29 transfer regression, upward marginal reversal, and the three adverse seed29 joint cells are all retained accurately. There is no best-seed substitution or significance claim.

## Resolved display issue

Six half-way decimal displays initially depended on binary floating formatting. The final manuscript explicitly uses decimal ROUND_HALF_UP and displays Table5 Black/17 disagreement4.90; Pair-JS/17 disagreement2.72, same-wrong11.47, R86.85; Table3 seed17 Rdelta+0.62; Table2 Reflect E86.15. These are display corrections, not changed outcomes. No numerical fix remains required.

## Evidence limitations

- Checks establish manuscript-to-retained-table fidelity; this review did not rerun training or rebuild all 4.44 million predictions.
- Run/protocol records and locked-commit source corroborate declared design; they are not forensic proof of every historical external action.
- Current host_environment.json is a current hardware/version recheck, not a reconstructed training-time measurement.
- Citation bibliographic/source accuracy is outside this numerical audit; no conference acceptance judgment is made.
- Configured host identity is known, runtime model self-identification is unavailable; semantic assurance is provisional.

Primary-input SHA256 union contains 112 files. Full hashes and exact per-claim evidence values are in `PAPER_CLAIM_AUDIT.json`; snapshots and check script are in `paper/audit_inputs/trace/`.

## All claims

| ID | Location | Paper value | Evidence value | Status |
|---|---|---|---|---|
| 1 | generated_results.tex macro PairCEClean | [86.92, 0.18] | [86.92333333, 0.1761628035] | rounding_ok |
| 2 | generated_results.tex macro PairJSClean | [87.23, 0.25] | [87.23333333, 0.2478574859] | rounding_ok |
| 3 | generated_results.tex macro DeltaClean | [0.31, 0.42] | [0.31, 0.4158124577] | rounding_ok |
| 4 | generated_results.tex macro PairCEBothCorrect | [85.12, 0.13] | [85.11861111, 0.1319730963] | rounding_ok |
| 5 | generated_results.tex macro PairJSBothCorrect | [85.66, 0.21] | [85.66166667, 0.2063236401] | rounding_ok |
| 6 | generated_results.tex macro DeltaBothCorrect | [0.54, 0.33] | [0.5430555556, 0.3304566846] | rounding_ok |
| 7 | generated_results.tex macro PairCEDisagreement | [3.29, 0.06] | [3.285, 0.05969249906] | rounding_ok |
| 8 | generated_results.tex macro PairJSDisagreement | [2.71, 0.01] | [2.706666667, 0.009824855102] | rounding_ok |
| 9 | generated_results.tex macro DeltaDisagreement | [-0.58, 0.06] | [-0.5783333333, 0.05634713835] | rounding_ok |
| 10 | generated_results.tex macro PairCESameWrong | [11.6, 0.09] | [11.59638889, 0.08952549813] | rounding_ok |
| 11 | generated_results.tex macro PairJSSameWrong | [11.63, 0.22] | [11.63166667, 0.2161034346] | rounding_ok |
| 12 | generated_results.tex macro DeltaSameWrong | [0.04, 0.31] | [0.03527777778, 0.3055213365] | rounding_ok |
| 13 | generated_results.tex macro PairCEBlack | [86.53, 0.1] | [86.53416667, 0.1011187421] | rounding_ok |
| 14 | generated_results.tex macro PairJSBlack | [86.81, 0.19] | [86.80805556, 0.1873616774] | rounding_ok |
| 15 | generated_results.tex macro DeltaBlack | [0.27, 0.29] | [0.2738888889, 0.2883939403] | rounding_ok |
| 16 | generated_results.tex macro PairCEReflect | [86.28, 0.13] | [86.27916667, 0.1292956345] | rounding_ok |
| 17 | generated_results.tex macro PairJSReflect | [86.63, 0.25] | [86.63194444, 0.2511699476] | rounding_ok |
| 18 | generated_results.tex macro DeltaReflect | [0.35, 0.37] | [0.3527777778, 0.3703061171] | rounding_ok |
| 19 | generated_results.tex macro PairCEReplicate | [86.19, 0.19] | [86.18555556, 0.1884998035] | rounding_ok |
| 20 | generated_results.tex macro PairJSReplicate | [86.46, 0.19] | [86.45972222, 0.1880645821] | rounding_ok |
| 21 | generated_results.tex macro DeltaReplicate | [0.27, 0.35] | [0.2741666667, 0.3528465593] | rounding_ok |
| 22 | MainResultsTable Black clean_accuracy | [86.2, 0.37] | [86.19666666666667, 0.36746881953893146] | rounding_ok |
| 23 | MainResultsTable Black both_correct_accuracy | [83.87, 0.37] | [83.87138888666667, 0.36975060318359754] | rounding_ok |
| 24 | MainResultsTable Black disagreement_rate | [4.64, 0.23] | [4.6430555553333335, 0.22596142347488482] | rounding_ok |
| 25 | MainResultsTable Black same_wrong_rate | [11.49, 0.26] | [11.485555553333334, 0.264839224209009] | rounding_ok |
| 26 | MainResultsTable Black training_seconds | [119.44, 8.75] | [119.4432367, 8.752322484049422] | rounding_ok |
| 27 | MainResultsTable Black mean_epoch_seconds | [9.92, 0.73] | [9.916377633, 0.7281436152628978] | rounding_ok |
| 28 | MainResultsTable Black peak_memory_bytes | [783.52, 0.0] | [783.517333984375, 0.0] | rounding_ok |
| 29 | MainResultsTable Reflect clean_accuracy | [86.98, 0.08] | [86.97666666666667, 0.07505553499464715] | rounding_ok |
| 30 | MainResultsTable Reflect both_correct_accuracy | [83.66, 0.13] | [83.66444444333334, 0.12532273384553588] | rounding_ok |
| 31 | MainResultsTable Reflect disagreement_rate | [5.55, 0.22] | [5.550833333333333, 0.21750638533091896] | rounding_ok |
| 32 | MainResultsTable Reflect same_wrong_rate | [10.78, 0.09] | [10.784722219999999, 0.09229456753404489] | rounding_ok |
| 33 | MainResultsTable Reflect training_seconds | [119.22, 3.56] | [119.22283656666667, 3.55849144950343] | rounding_ok |
| 34 | MainResultsTable Reflect mean_epoch_seconds | [9.9, 0.3] | [9.897721581666667, 0.2975617849299019] | rounding_ok |
| 35 | MainResultsTable Reflect peak_memory_bytes | [783.52, 0.0] | [783.517333984375, 0.0] | rounding_ok |
| 36 | MainResultsTable Pair-CE clean_accuracy | [86.92, 0.18] | [86.92333333333333, 0.17616280348965221] | rounding_ok |
| 37 | MainResultsTable Pair-CE both_correct_accuracy | [85.12, 0.13] | [85.11861111, 0.13197310004386098] | rounding_ok |
| 38 | MainResultsTable Pair-CE disagreement_rate | [3.29, 0.06] | [3.285, 0.05969249899601197] | rounding_ok |
| 39 | MainResultsTable Pair-CE same_wrong_rate | [11.6, 0.09] | [11.59638889, 0.08952549572711263] | rounding_ok |
| 40 | MainResultsTable Pair-CE training_seconds | [249.0, 4.81] | [249.0002736, 4.807473533045181] | rounding_ok |
| 41 | MainResultsTable Pair-CE mean_epoch_seconds | [20.71, 0.4] | [20.7120786, 0.40044945599599485] | rounding_ok |
| 42 | MainResultsTable Pair-CE peak_memory_bytes | [971.1, 0.0] | [971.098876953125, 0.0] | rounding_ok |
| 43 | MainResultsTable Pair-JS clean_accuracy | [87.23, 0.25] | [87.23333333333333, 0.24785748593361526] | rounding_ok |
| 44 | MainResultsTable Pair-JS both_correct_accuracy | [85.66, 0.21] | [85.66166666666666, 0.2063236425430235] | rounding_ok |
| 45 | MainResultsTable Pair-JS disagreement_rate | [2.71, 0.01] | [2.7066666666666666, 0.009824855328310001] | rounding_ok |
| 46 | MainResultsTable Pair-JS same_wrong_rate | [11.63, 0.22] | [11.631666666666668, 0.2161034321157866] | rounding_ok |
| 47 | MainResultsTable Pair-JS training_seconds | [251.29, 8.54] | [251.29393433333334, 8.543248181033254] | rounding_ok |
| 48 | MainResultsTable Pair-JS mean_epoch_seconds | [20.9, 0.71] | [20.903144993333335, 0.7107415272014586] | rounding_ok |
| 49 | MainResultsTable Pair-JS peak_memory_bytes | [971.1, 0.0] | [971.098876953125, 0.0] | rounding_ok |
| 50 | FillResultsTable Black accuracy_B | [86.16, 0.3] | [86.16305555666666, 0.3016440323767681] | rounding_ok |
| 51 | FillResultsTable Black accuracy_R | [85.27, 0.35] | [85.26861111, 0.34696535013787805] | rounding_ok |
| 52 | FillResultsTable Black accuracy_E | [85.19, 0.32] | [85.19388888666667, 0.3180390571213363] | rounding_ok |
| 53 | FillResultsTable Reflect accuracy_B | [85.39, 0.11] | [85.38555555666666, 0.11163349236908164] | rounding_ok |
| 54 | FillResultsTable Reflect accuracy_R | [86.34, 0.07] | [86.33972222333334, 0.0678761833673506] | rounding_ok |
| 55 | FillResultsTable Reflect accuracy_E | [86.15, 0.16] | [86.145, 0.15536471708174424] | rounding_ok |
| 56 | FillResultsTable Pair-CE accuracy_B | [86.53, 0.1] | [86.53416667, 0.10111874208078281] | rounding_ok |
| 57 | FillResultsTable Pair-CE accuracy_R | [86.28, 0.13] | [86.27916666666667, 0.12929563139264474] | rounding_ok |
| 58 | FillResultsTable Pair-CE accuracy_E | [86.19, 0.19] | [86.18555555666667, 0.18849980220050047] | rounding_ok |
| 59 | FillResultsTable Pair-JS accuracy_B | [86.81, 0.19] | [86.80805555333333, 0.18736167812450813] | rounding_ok |
| 60 | FillResultsTable Pair-JS accuracy_R | [86.63, 0.25] | [86.63194444333334, 0.2511699472063253] | rounding_ok |
| 61 | FillResultsTable Pair-JS accuracy_E | [86.46, 0.19] | [86.45972222, 0.1880645803874227] | rounding_ok |
| 62 | Table 2 delta accuracy_B | [0.27, 0.29] | [0.2738888889, 0.2883939403] | rounding_ok |
| 63 | Table 2 delta accuracy_R | [0.35, 0.37] | [0.3527777778, 0.3703061171] | rounding_ok |
| 64 | Table 2 delta accuracy_E | [0.27, 0.35] | [0.2741666667, 0.3528465593] | rounding_ok |
| 65 | Table 3 seed 17 clean_accuracy | [0.54] | [0.54] | exact_match |
| 66 | Table 3 seed 17 both_correct_accuracy | [0.74] | [0.7441666667] | rounding_ok |
| 67 | Table 3 seed 17 disagreement_rate | [-0.55] | [-0.5483333333] | rounding_ok |
| 68 | Table 3 seed 17 same_wrong_rate | [-0.2] | [-0.1958333333] | rounding_ok |
| 69 | Table 3 seed 17 accuracy_B | [0.48] | [0.4791666667] | rounding_ok |
| 70 | Table 3 seed 17 accuracy_R | [0.62] | [0.615] | rounding_ok |
| 71 | Table 3 seed 17 accuracy_E | [0.52] | [0.5208333333] | rounding_ok |
| 72 | Table 3 seed 29 clean_accuracy | [-0.17] | [-0.17] | exact_match |
| 73 | Table 3 seed 29 both_correct_accuracy | [0.16] | [0.1616666667] | rounding_ok |
| 74 | Table 3 seed 29 disagreement_rate | [-0.54] | [-0.5433333333] | rounding_ok |
| 75 | Table 3 seed 29 same_wrong_rate | [0.38] | [0.3816666667] | rounding_ok |
| 76 | Table 3 seed 29 accuracy_B | [-0.06] | [-0.05583333333] | rounding_ok |
| 77 | Table 3 seed 29 accuracy_R | [-0.07] | [-0.07083333333] | rounding_ok |
| 78 | Table 3 seed 29 accuracy_E | [-0.13] | [-0.13] | exact_match |
| 79 | Table 3 seed 43 clean_accuracy | [0.56] | [0.56] | exact_match |
| 80 | Table 3 seed 43 both_correct_accuracy | [0.72] | [0.7233333333] | rounding_ok |
| 81 | Table 3 seed 43 disagreement_rate | [-0.64] | [-0.6433333333] | rounding_ok |
| 82 | Table 3 seed 43 same_wrong_rate | [-0.08] | [-0.08] | exact_match |
| 83 | Table 3 seed 43 accuracy_B | [0.4] | [0.3983333333] | rounding_ok |
| 84 | Table 3 seed 43 accuracy_R | [0.51] | [0.5141666667] | rounding_ok |
| 85 | Table 3 seed 43 accuracy_E | [0.43] | [0.4316666667] | rounding_ok |
| 86 | Table 3 mean clean_accuracy | [0.31, 0.42] | [0.31, 0.4158124577] | rounding_ok |
| 87 | Table 3 mean both_correct_accuracy | [0.54, 0.33] | [0.5430555556, 0.3304566846] | rounding_ok |
| 88 | Table 3 mean disagreement_rate | [-0.58, 0.06] | [-0.5783333333, 0.05634713835] | rounding_ok |
| 89 | Table 3 mean same_wrong_rate | [0.04, 0.31] | [0.03527777778, 0.3055213365] | rounding_ok |
| 90 | Table 3 mean accuracy_B | [0.27, 0.29] | [0.2738888889, 0.2883939403] | rounding_ok |
| 91 | Table 3 mean accuracy_R | [0.35, 0.37] | [0.3527777778, 0.3703061171] | rounding_ok |
| 92 | Table 3 mean accuracy_E | [0.27, 0.35] | [0.2741666667, 0.3528465593] | rounding_ok |
| 93 | Table 5 Black seed 17 clean_accuracy | [85.96] | [85.96] | exact_match |
| 94 | Table 5 Black seed 17 both_correct_accuracy | [83.66] | [83.66] | exact_match |
| 95 | Table 5 Black seed 17 disagreement_rate | [4.9] | [4.895] | rounding_ok |
| 96 | Table 5 Black seed 17 same_wrong_rate | [11.45] | [11.445] | rounding_ok |
| 97 | Table 5 Black seed 17 accuracy_B | [86.13] | [86.13166667] | rounding_ok |
| 98 | Table 5 Black seed 17 accuracy_R | [85.12] | [85.12083333] | rounding_ok |
| 99 | Table 5 Black seed 17 accuracy_E | [85.05] | [85.05083333] | rounding_ok |
| 100 | Table 5 Black seed 17 training_seconds | [111.29] | [111.2927903] | rounding_ok |
| 101 | Table 5 Black seed 17 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 102 | Table 5 Reflect seed 17 clean_accuracy | [87.05] | [87.05] | exact_match |
| 103 | Table 5 Reflect seed 17 both_correct_accuracy | [83.52] | [83.52083333] | rounding_ok |
| 104 | Table 5 Reflect seed 17 disagreement_rate | [5.8] | [5.800833333] | rounding_ok |
| 105 | Table 5 Reflect seed 17 same_wrong_rate | [10.68] | [10.67833333] | rounding_ok |
| 106 | Table 5 Reflect seed 17 accuracy_B | [85.26] | [85.25666667] | rounding_ok |
| 107 | Table 5 Reflect seed 17 accuracy_R | [86.42] | [86.41666667] | rounding_ok |
| 108 | Table 5 Reflect seed 17 accuracy_E | [86.24] | [86.2425] | rounding_ok |
| 109 | Table 5 Reflect seed 17 training_seconds | [115.46] | [115.4594024] | rounding_ok |
| 110 | Table 5 Reflect seed 17 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 111 | Table 5 Pair-CE seed 17 clean_accuracy | [86.87] | [86.87] | exact_match |
| 112 | Table 5 Pair-CE seed 17 both_correct_accuracy | [85.08] | [85.07583333] | rounding_ok |
| 113 | Table 5 Pair-CE seed 17 disagreement_rate | [3.26] | [3.263333333] | rounding_ok |
| 114 | Table 5 Pair-CE seed 17 same_wrong_rate | [11.66] | [11.66083333] | rounding_ok |
| 115 | Table 5 Pair-CE seed 17 accuracy_B | [86.46] | [86.45916667] | rounding_ok |
| 116 | Table 5 Pair-CE seed 17 accuracy_R | [86.23] | [86.23] | exact_match |
| 117 | Table 5 Pair-CE seed 17 accuracy_E | [86.12] | [86.1225] | rounding_ok |
| 118 | Table 5 Pair-CE seed 17 training_seconds | [253.61] | [253.6105839] | rounding_ok |
| 119 | Table 5 Pair-CE seed 17 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 120 | Table 5 Pair-JS seed 17 clean_accuracy | [87.41] | [87.41] | exact_match |
| 121 | Table 5 Pair-JS seed 17 both_correct_accuracy | [85.82] | [85.82] | exact_match |
| 122 | Table 5 Pair-JS seed 17 disagreement_rate | [2.72] | [2.715] | rounding_ok |
| 123 | Table 5 Pair-JS seed 17 same_wrong_rate | [11.47] | [11.465] | rounding_ok |
| 124 | Table 5 Pair-JS seed 17 accuracy_B | [86.94] | [86.93833333] | rounding_ok |
| 125 | Table 5 Pair-JS seed 17 accuracy_R | [86.85] | [86.845] | rounding_ok |
| 126 | Table 5 Pair-JS seed 17 accuracy_E | [86.64] | [86.64333333] | rounding_ok |
| 127 | Table 5 Pair-JS seed 17 training_seconds | [245.26] | [245.2588158] | rounding_ok |
| 128 | Table 5 Pair-JS seed 17 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 129 | Table 5 Black seed 29 clean_accuracy | [86.01] | [86.01] | exact_match |
| 130 | Table 5 Black seed 29 both_correct_accuracy | [83.66] | [83.65583333] | rounding_ok |
| 131 | Table 5 Black seed 29 disagreement_rate | [4.58] | [4.575833333] | rounding_ok |
| 132 | Table 5 Black seed 29 same_wrong_rate | [11.77] | [11.76833333] | rounding_ok |
| 133 | Table 5 Black seed 29 accuracy_B | [85.88] | [85.87833333] | rounding_ok |
| 134 | Table 5 Black seed 29 accuracy_R | [85.02] | [85.02] | exact_match |
| 135 | Table 5 Black seed 29 accuracy_E | [84.97] | [84.9725] | rounding_ok |
| 136 | Table 5 Black seed 29 training_seconds | [118.34] | [118.3434414] | rounding_ok |
| 137 | Table 5 Black seed 29 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 138 | Table 5 Reflect seed 29 clean_accuracy | [86.98] | [86.98] | exact_match |
| 139 | Table 5 Reflect seed 29 both_correct_accuracy | [83.75] | [83.75166667] | rounding_ok |
| 140 | Table 5 Reflect seed 29 disagreement_rate | [5.41] | [5.405] | rounding_ok |
| 141 | Table 5 Reflect seed 29 same_wrong_rate | [10.84] | [10.84333333] | rounding_ok |
| 142 | Table 5 Reflect seed 29 accuracy_B | [85.45] | [85.45166667] | rounding_ok |
| 143 | Table 5 Reflect seed 29 accuracy_R | [86.29] | [86.28833333] | rounding_ok |
| 144 | Table 5 Reflect seed 29 accuracy_E | [86.23] | [86.22666667] | rounding_ok |
| 145 | Table 5 Reflect seed 29 training_seconds | [119.68] | [119.6761686] | rounding_ok |
| 146 | Table 5 Reflect seed 29 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 147 | Table 5 Pair-CE seed 29 clean_accuracy | [87.12] | [87.12] | exact_match |
| 148 | Table 5 Pair-CE seed 29 both_correct_accuracy | [85.27] | [85.26666667] | rounding_ok |
| 149 | Table 5 Pair-CE seed 29 disagreement_rate | [3.24] | [3.239166667] | rounding_ok |
| 150 | Table 5 Pair-CE seed 29 same_wrong_rate | [11.49] | [11.49416667] | rounding_ok |
| 151 | Table 5 Pair-CE seed 29 accuracy_B | [86.65] | [86.64916667] | rounding_ok |
| 152 | Table 5 Pair-CE seed 29 accuracy_R | [86.43] | [86.42583333] | rounding_ok |
| 153 | Table 5 Pair-CE seed 29 accuracy_E | [86.4] | [86.3975] | rounding_ok |
| 154 | Table 5 Pair-CE seed 29 training_seconds | [244.02] | [244.0173244] | rounding_ok |
| 155 | Table 5 Pair-CE seed 29 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 156 | Table 5 Pair-JS seed 29 clean_accuracy | [86.95] | [86.95] | exact_match |
| 157 | Table 5 Pair-JS seed 29 both_correct_accuracy | [85.43] | [85.42833333] | rounding_ok |
| 158 | Table 5 Pair-JS seed 29 disagreement_rate | [2.7] | [2.695833333] | rounding_ok |
| 159 | Table 5 Pair-JS seed 29 same_wrong_rate | [11.88] | [11.87583333] | rounding_ok |
| 160 | Table 5 Pair-JS seed 29 accuracy_B | [86.59] | [86.59333333] | rounding_ok |
| 161 | Table 5 Pair-JS seed 29 accuracy_R | [86.36] | [86.355] | rounding_ok |
| 162 | Table 5 Pair-JS seed 29 accuracy_E | [86.27] | [86.2675] | rounding_ok |
| 163 | Table 5 Pair-JS seed 29 training_seconds | [261.07] | [261.0694591] | rounding_ok |
| 164 | Table 5 Pair-JS seed 29 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 165 | Table 5 Black seed 43 clean_accuracy | [86.62] | [86.62] | exact_match |
| 166 | Table 5 Black seed 43 both_correct_accuracy | [84.3] | [84.29833333] | rounding_ok |
| 167 | Table 5 Black seed 43 disagreement_rate | [4.46] | [4.458333333] | rounding_ok |
| 168 | Table 5 Black seed 43 same_wrong_rate | [11.24] | [11.24333333] | rounding_ok |
| 169 | Table 5 Black seed 43 accuracy_B | [86.48] | [86.47916667] | rounding_ok |
| 170 | Table 5 Black seed 43 accuracy_R | [85.67] | [85.665] | rounding_ok |
| 171 | Table 5 Black seed 43 accuracy_E | [85.56] | [85.55833333] | rounding_ok |
| 172 | Table 5 Black seed 43 training_seconds | [128.69] | [128.6934784] | rounding_ok |
| 173 | Table 5 Black seed 43 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 174 | Table 5 Reflect seed 43 clean_accuracy | [86.9] | [86.9] | exact_match |
| 175 | Table 5 Reflect seed 43 both_correct_accuracy | [83.72] | [83.72083333] | rounding_ok |
| 176 | Table 5 Reflect seed 43 disagreement_rate | [5.45] | [5.446666667] | rounding_ok |
| 177 | Table 5 Reflect seed 43 same_wrong_rate | [10.83] | [10.8325] | rounding_ok |
| 178 | Table 5 Reflect seed 43 accuracy_B | [85.45] | [85.44833333] | rounding_ok |
| 179 | Table 5 Reflect seed 43 accuracy_R | [86.31] | [86.31416667] | rounding_ok |
| 180 | Table 5 Reflect seed 43 accuracy_E | [85.97] | [85.96583333] | rounding_ok |
| 181 | Table 5 Reflect seed 43 training_seconds | [122.53] | [122.5329387] | rounding_ok |
| 182 | Table 5 Reflect seed 43 peak_memory_bytes | [783.52] | [783.517333984375] | rounding_ok |
| 183 | Table 5 Pair-CE seed 43 clean_accuracy | [86.78] | [86.78] | exact_match |
| 184 | Table 5 Pair-CE seed 43 both_correct_accuracy | [85.01] | [85.01333333] | rounding_ok |
| 185 | Table 5 Pair-CE seed 43 disagreement_rate | [3.35] | [3.3525] | rounding_ok |
| 186 | Table 5 Pair-CE seed 43 same_wrong_rate | [11.63] | [11.63416667] | rounding_ok |
| 187 | Table 5 Pair-CE seed 43 accuracy_B | [86.49] | [86.49416667] | rounding_ok |
| 188 | Table 5 Pair-CE seed 43 accuracy_R | [86.18] | [86.18166667] | rounding_ok |
| 189 | Table 5 Pair-CE seed 43 accuracy_E | [86.04] | [86.03666667] | rounding_ok |
| 190 | Table 5 Pair-CE seed 43 training_seconds | [249.37] | [249.3729125] | rounding_ok |
| 191 | Table 5 Pair-CE seed 43 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 192 | Table 5 Pair-JS seed 43 clean_accuracy | [87.34] | [87.34] | exact_match |
| 193 | Table 5 Pair-JS seed 43 both_correct_accuracy | [85.74] | [85.73666667] | rounding_ok |
| 194 | Table 5 Pair-JS seed 43 disagreement_rate | [2.71] | [2.709166667] | rounding_ok |
| 195 | Table 5 Pair-JS seed 43 same_wrong_rate | [11.55] | [11.55416667] | rounding_ok |
| 196 | Table 5 Pair-JS seed 43 accuracy_B | [86.89] | [86.8925] | rounding_ok |
| 197 | Table 5 Pair-JS seed 43 accuracy_R | [86.7] | [86.69583333] | rounding_ok |
| 198 | Table 5 Pair-JS seed 43 accuracy_E | [86.47] | [86.46833333] | rounding_ok |
| 199 | Table 5 Pair-JS seed 43 training_seconds | [247.55] | [247.5535281] | rounding_ok |
| 200 | Table 5 Pair-JS seed 43 peak_memory_bytes | [971.1] | [971.098876953125] | rounding_ok |
| 201 | Table 4 Down both_correct_accuracy | [0.62, 0.31] | [0.6233333333333333, 0.3105013866188398] | rounding_ok |
| 202 | Table 4 Down disagreement_rate | [-0.55, 0.23] | [-0.5544444444666667, 0.2268953094996963] | rounding_ok |
| 203 | Table 4 Down accuracy_E | [0.32, 0.46] | [0.31666666666666665, 0.4609531188637541] | rounding_ok |
| 204 | Table 4 Left both_correct_accuracy | [0.45, 0.3] | [0.44666666666666666, 0.29554093534267334] | rounding_ok |
| 205 | Table 4 Left disagreement_rate | [-0.4, 0.15] | [-0.3977777777666667, 0.1503083250916324] | rounding_ok |
| 206 | Table 4 Left accuracy_E | [0.37, 0.26] | [0.36777777777666665, 0.25837813232357437] | rounding_ok |
| 207 | Table 4 Right both_correct_accuracy | [0.65, 0.3] | [0.6455555555666667, 0.2965417964804487] | rounding_ok |
| 208 | Table 4 Right disagreement_rate | [-0.74, 0.02] | [-0.7366666666666667, 0.018559214563720734] | rounding_ok |
| 209 | Table 4 Right accuracy_E | [0.28, 0.29] | [0.27555555555666666, 0.29349111917742676] | rounding_ok |
| 210 | Table 4 Up both_correct_accuracy | [0.46, 0.43] | [0.45666666667666667, 0.4294311482908782] | rounding_ok |
| 211 | Table 4 Up disagreement_rate | [-0.62, 0.07] | [-0.6244444444333334, 0.07350988850387308] | rounding_ok |
| 212 | Table 4 Up accuracy_E | [0.14, 0.43] | [0.13666666666666666, 0.43321793335597525] | rounding_ok |
| 213 | Section 4.3 magnitude 1 both_correct_accuracy | [0.45, 0.32] | [0.4525, 0.3166326736140792] | rounding_ok |
| 214 | Section 4.3 magnitude 2 both_correct_accuracy | [0.48, 0.35] | [0.47833333333333333, 0.3486790549105772] | rounding_ok |
| 215 | Section 4.3 magnitude 4 both_correct_accuracy | [0.7, 0.34] | [0.6983333333333334, 0.3384369709906607] | rounding_ok |
| 216 | Section 4.3 magnitude 1 disagreement_rate | [-0.45, 0.07] | [-0.4508333333333333, 0.07421814692737437] | rounding_ok |
| 217 | Section 4.3 magnitude 2 disagreement_rate | [-0.47, 0.08] | [-0.4683333333333333, 0.07751343969488991] | rounding_ok |
| 218 | Section 4.3 magnitude 4 disagreement_rate | [-0.82, 0.12] | [-0.8158333333333333, 0.12096831541082703] | rounding_ok |
| 219 | Section 4.3 magnitude 1 accuracy_E | [0.28, 0.41] | [0.27749999999999997, 0.40942795459030396] | rounding_ok |
| 220 | Section 4.3 magnitude 2 accuracy_E | [0.2, 0.38] | [0.19999999999999998, 0.38331612280205485] | rounding_ok |
| 221 | Section 4.3 magnitude 4 accuracy_E | [0.35, 0.28] | [0.345, 0.28063543967218396] | rounding_ok |
| 222 | Section 4.3 seed29 up | [-0.036667, -0.686667, 0.723333] | [-0.03666666667, -0.6866666667, 0.7233333333] | rounding_ok |
| 223 | Section 4.3 post-hoc seed29 left/1 | [-0.14, 0.4, -0.26] | [-0.14, 0.4, -0.26] | exact_match |
| 224 | Section 4.3 post-hoc seed29 down/2 | [-0.02, -0.18, 0.2] | [-0.02, -0.18, 0.2] | exact_match |
| 225 | Section 4.3 post-hoc seed29 up/2 | [-0.29, -0.32, 0.61] | [-0.29, -0.32, 0.61] | exact_match |
| 226 | sections/4_results.tex | 36 | 36 | exact_match |
| 227 | sections/4_results.tex | 3 | [["29", "left", "1"], ["29", "down", "2"], ["29", "up", "2"]] | exact_match |
| 228 | sections/4_results.tex | 12 | {"down/1": {"both_correct_accuracy": 0.65, "disagreement_rate": -0.5066666666666666}, "down/2": {"both_correct_accuracy": 0.39, "disagreement_rate": -0.3933333333333333}, "down/4": {"both_correct_accuracy": 0.8300000000000001, "disagreement_rate": -0.7633333333333333}, "left/1": {"both_correct_accuracy": 0.4166666666666667, "disagreement_rate": -0.15333333333333332}, "left/2": {"both_correct_accuracy": 0.4666666666666667, "disagreement_rate": -0.3466666666666666}, "left/4": {"both_correct_accuracy": 0.45666666666666667, "disagreement_rate": -0.6933333333333334}, "right/1": {"both_correct_accuracy": 0.38333333333333336, "disagreement_rate": -0.5466666666666666}, "right/2": {"both_correct_accuracy": 0.72, "disagreement_rate": -0.6799999999999999}, "right/4": {"both_correct_accuracy": 0.8333333333333334, "disagreement_rate": -0.9833333333333334}, "up/1": {"both_correct_accuracy": 0.36000000000000004, "disagreement_rate": -0.5966666666666667}, "up/2": {"both_correct_accuracy": 0.33666666666666667, "disagreement_rate": -0.45333333333333337}, "up/4": {"both_correct_accuracy": 0.6733333333333333, "disagreement_rate": -0.8233333333333334}} | exact_match |
| 229 | sections/4_results.tex | 9 | [["17", "1", "0.675", "-0.5325"], ["17", "2", "0.6125", "-0.39"], ["17", "4", "0.945", "-0.7225"], ["29", "1", "0.09", "-0.3875"], ["29", "2", "0.0825", "-0.47"], ["29", "4", "0.3125", "-0.7725"], ["43", "1", "0.5925", "-0.4325"], ["43", "2", "0.74", "-0.545"], ["43", "4", "0.8375", "-0.9525"]] | exact_match |
| 230 | sections/4_results.tex | 4 | {"down": {"both_correct_accuracy": 0.6233333333333333, "disagreement_rate": -0.5544444444666667}, "left": {"both_correct_accuracy": 0.44666666666666666, "disagreement_rate": -0.3977777777666667}, "right": {"both_correct_accuracy": 0.6455555555666667, "disagreement_rate": -0.7366666666666667}, "up": {"both_correct_accuracy": 0.45666666667666667, "disagreement_rate": -0.6244444444333334}} | exact_match |
| 231 | sections/4_results.tex | 4 | {"both_correct": {"1": 0.4525, "2": 0.47833333333333333, "4": 0.6983333333333334}, "disagreement": {"1": -0.4508333333333333, "2": -0.4683333333333333, "4": -0.8158333333333333}} | exact_match |
| 232 | sections/4_results.tex | {"negative_magnitudes": [1, 2], "negative_directions": ["down", "right", "up"]} | {"magnitude": [["1", "-0.195"], ["2", "-0.2425"], ["4", "0.0475"]], "direction": [["down", "-0.17"], ["left", "0.07333333333"], ["right", "-0.06333333333"], ["up", "-0.36"]]} | exact_match |
| 233 | sections/4_results.tex | 3 | [{"seed": "17", "both_correct_accuracy_pp": "0.7441666667", "disagreement_rate_pp": "-0.5483333333"}, {"seed": "29", "both_correct_accuracy_pp": "0.1616666667", "disagreement_rate_pp": "-0.5433333333"}, {"seed": "43", "both_correct_accuracy_pp": "0.7233333333", "disagreement_rate_pp": "-0.6433333333"}] | exact_match |
| 234 | sections/4_results.tex | [-0.17, -0.13, -0.06, -0.07] | {"clean_accuracy_pp": "-0.17", "both_correct_accuracy_pp": "0.1616666667", "disagreement_rate_pp": "-0.5433333333", "same_wrong_rate_pp": "0.3816666667", "accuracy_B_pp": "-0.05583333333", "accuracy_R_pp": "-0.07083333333", "accuracy_E_pp": "-0.13"} | exact_match |
| 235 | sections/4_results.tex | [17, 43] | [{"seed": "17", "clean_accuracy_pp": "0.54", "both_correct_accuracy_pp": "0.7441666667", "disagreement_rate_pp": "-0.5483333333", "same_wrong_rate_pp": "-0.1958333333", "accuracy_B_pp": "0.4791666667", "accuracy_R_pp": "0.615", "accuracy_E_pp": "0.5208333333"}, {"seed": "43", "clean_accuracy_pp": "0.56", "both_correct_accuracy_pp": "0.7233333333", "disagreement_rate_pp": "-0.6433333333", "same_wrong_rate_pp": "-0.08", "accuracy_B_pp": "0.3983333333", "accuracy_R_pp": "0.5141666667", "accuracy_E_pp": "0.4316666667"}] | exact_match |
| 236 | sections/4_results.tex | {"same_wrong": 0.38, "both_correct": 0.16} | {"clean_accuracy_pp": "-0.17", "both_correct_accuracy_pp": "0.1616666667", "disagreement_rate_pp": "-0.5433333333", "same_wrong_rate_pp": "0.3816666667", "accuracy_B_pp": "-0.05583333333", "accuracy_R_pp": "-0.07083333333", "accuracy_E_pp": "-0.13"} | exact_match |
| 237 | sections/4_results.tex | Reflect clean > Black; Reflect D > Black; Reflect C < Black | [{"group": "Black", "metric": "clean_accuracy", "mean_pct": "86.19666667", "sample_std_pct": "0.3674688195", "n_seeds": "3"}, {"group": "Black", "metric": "both_correct_accuracy", "mean_pct": "83.87138889", "sample_std_pct": "0.3697506041", "n_seeds": "3"}, {"group": "Black", "metric": "disagreement_rate", "mean_pct": "4.643055556", "sample_std_pct": "0.2259614233", "n_seeds": "3"}, {"group": "Reflect", "metric": "clean_accuracy", "mean_pct": "86.97666667", "sample_std_pct": "0.07505553499", "n_seeds": "3"}, {"group": "Reflect", "metric": "both_correct_accuracy", "mean_pct": "83.66444444", "sample_std_pct": "0.1253227315", "n_seeds": "3"}, {"group": "Reflect", "metric": "disagreement_rate", "mean_pct": "5.550833333", "sample_std_pct": "0.2175063856", "n_seeds": "3"}] | exact_match |
| 238 | sections/4_results.tex | Pair-CE and Pair-JS C above/D below both single-fill references | [{"group": "Black", "metric": "both_correct_accuracy", "mean_pct": "83.87138889", "sample_std_pct": "0.3697506041", "n_seeds": "3"}, {"group": "Black", "metric": "disagreement_rate", "mean_pct": "4.643055556", "sample_std_pct": "0.2259614233", "n_seeds": "3"}, {"group": "Pair-CE", "metric": "both_correct_accuracy", "mean_pct": "85.11861111", "sample_std_pct": "0.1319730963", "n_seeds": "3"}, {"group": "Pair-CE", "metric": "disagreement_rate", "mean_pct": "3.285", "sample_std_pct": "0.05969249906", "n_seeds": "3"}, {"group": "Pair-JS", "metric": "both_correct_accuracy", "mean_pct": "85.66166667", "sample_std_pct": "0.2063236401", "n_seeds": "3"}, {"group": "Pair-JS", "metric": "disagreement_rate", "mean_pct": "2.706666667", "sample_std_pct": "0.009824855102", "n_seeds": "3"}, {"group": "Reflect", "metric": "both_correct_accuracy", "mean_pct": "83.66444444", "sample_std_pct": "0.1253227315", "n_seeds": "3"}, {"group": "Reflect", "metric": "disagreement_rate", "mean_pct": "5.550833333", "sample_std_pct": "0.2175063856", "n_seeds": "3"}] | exact_match |
| 239 | sections/4_results.tex | 540000 | [540000, 540000, 540000, 540000, 540000, 540000, 540000, 540000, 540000, 540000, 540000, 540000] | exact_match |
| 240 | sections/4_results.tex | [540000, 1080000] | {"Black": [540000], "Reflect": [540000], "Pair-CE": [1080000], "Pair-JS": [1080000]} | exact_match |
| 241 | sections/4_results.tex | [269722, 40.55104] | {"parameters": 269722, "conv_linear_macs_per_image": 40551040, "definition": "Conv2d and Linear forward multiply-accumulate count; excludes BN, activation, pooling, loss and backward. A MAC is one multiplication plus accumulation. This is an analytical count, not measured device FLOPs.", "single_branch_transformed_images_per_run": 540000, "paired_transformed_images_per_run": 1080000, "layers": [{"layer": "conv1", "type": "Conv2d", "macs_per_image": 442368}, {"layer": "stage1.0.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage1.0.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage1.1.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage1.1.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage1.2.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage1.2.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage2.0.conv1", "type": "Conv2d", "macs_per_image": 1179648}, {"layer": "stage2.0.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage2.1.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage2.1.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage2.2.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage2.2.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage3.0.conv1", "type": "Conv2d", "macs_per_image": 1179648}, {"layer": "stage3.0.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage3.1.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage3.1.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage3.2.conv1", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "stage3.2.conv2", "type": "Conv2d", "macs_per_image": 2359296}, {"layer": "fc", "type": "Linear", "macs_per_image": 640}]} | exact_match |
| 242 | sections/4_results.tex | 2216.881 | 2216.8808436249383 | exact_match |
| 243 | sections/4_results.tex | [249.0, 4.81, 251.29, 8.54] | {"Pair-CE": [249.0002735973297, 4.807473535651335], "Pair-JS": [251.29393434732143, 8.543248187185943]} | exact_match |
| 244 | sections/4_results.tex | [783.52, 971.1] | [783.517333984375, 971.098876953125] | exact_match |
| 245 | Appendix A.1 means | [0.4915135944, 0.4823147097, 0.446813838] | [0.49151359443082776, 0.48231470971200985, 0.4468138379970043] | rounding_ok |
| 246 | Appendix A.1 standard deviations | [0.247050927, 0.2434797189, 0.2615095063] | [0.24705092701492043, 0.24347971893365983, 0.26150950634265074] | rounding_ok |
| 247 | sections/3_protocol.tex | {"shape": [3, 32, 32], "classes": 10} | {"shape": [3, 32, 32], "classes": 10} | exact_match |
| 248 | sections/3_protocol.tex | {"seed": 2026, "validation_per_class": 500, "train": 45000, "validation": 5000} | {"seed": 2026, "validation_per_class": 500, "train": 45000, "validation": 5000} | exact_match |
| 249 | sections/3_protocol.tex | 10000 | 10000 | exact_match |
| 250 | sections/3_protocol.tex | 255 | 255 | exact_match |
| 251 | sections/3_protocol.tex | 0.5 | 0.5 | exact_match |
| 252 | sections/3_protocol.tex | {"pad": 4, "crop": [32, 32], "origin": "4-dy,4-dx"} | {"pad": 4, "crop": [32, 32], "origin": "4-dy,4-dx"} | exact_match |
| 253 | sections/3_protocol.tex | 80 | 80 | exact_match |
| 254 | sections/3_protocol.tex | {"B": "constant 0", "R": "reflect", "E": "replicate"} | {"B": "constant 0", "R": "reflect", "E": "replicate"} | exact_match |
| 255 | sections/3_protocol.tex | {"order": "fill/crop then normalize"} | {"order": "fill/crop then normalize"} | exact_match |
| 256 | sections/3_protocol.tex | {"stem": 3, "stages": 3, "blocks_per_stage": 3, "widths": [16, 32, 64]} | {"stem": 3, "stages": 3, "blocks_per_stage": 3, "widths": [16, 32, 64]} | exact_match |
| 257 | sections/3_protocol.tex | {"stride": 2, "channel_padding": "symmetric zeros"} | {"stride": 2, "channel_padding": "symmetric zeros"} | exact_match |
| 258 | sections/3_protocol.tex | {"conv": "Kaiming fan_out", "BN_scale": 1, "BN_bias": 0} | {"conv": "Kaiming fan_out", "BN_scale": 1, "BN_bias": 0} | exact_match |
| 259 | sections/3_protocol.tex | 128 | 128 | exact_match |
| 260 | sections/3_protocol.tex | 256 | 256 | exact_match |
| 261 | sections/3_protocol.tex | {"seeds": [17, 29, 43], "matched_initialization": true, "matched_augmentations": true} | {"seeds": [17, 29, 43], "matched_initialization": true, "matched_augmentations": true} | exact_match |
| 262 | sections/3_protocol.tex | {"components": ["seed", "epoch", 2026]} | {"components": ["seed", "epoch", 2026]} | exact_match |
| 263 | sections/3_protocol.tex | {"Pair-CE": 0, "Pair-JS": 1} | {"Pair-CE": 0, "Pair-JS": 1} | exact_match |
| 264 | sections/3_protocol.tex | {"raw_JS_computed_for_both": true} | {"raw_JS_computed_for_both": true} | exact_match |
| 265 | sections/3_protocol.tex | {"lr": 0.1, "momentum": 0.9, "weight_decay": 0.0005, "all_parameters": true} | {"lr": 0.1, "momentum": 0.9, "weight_decay": 0.0005, "all_parameters": true} | exact_match |
| 266 | sections/3_protocol.tex | {"T_max": 12, "eta_min": 0} | {"T_max": 12, "eta_min": 0} | exact_match |
| 267 | sections/3_protocol.tex | {"seeds": [17, 29, 43], "runs": 12} | {"seeds": [17, 29, 43], "runs": 12} | exact_match |
| 268 | sections/3_protocol.tex | {"planned": 60, "locked": 12} | {"planned": 60, "locked": 12} | exact_match |
| 269 | sections/3_protocol.tex | {"checkpoint_selection": "last epoch", "optional_lambda_sweep": false} | {"checkpoint_selection": "last epoch", "optional_lambda_sweep": false} | exact_match |
| 270 | sections/3_protocol.tex | {"training_E": false, "validation_E": false} | {"training_E": false, "validation_E": false} | exact_match |
| 271 | sections/3_protocol.tex | {"magnitudes": [1, 2, 4], "directions": 4, "shifts": 12} | {"magnitudes": [1, 2, 4], "directions": 4, "shifts": 12} | exact_match |
| 272 | sections/3_protocol.tex | {"per_image": 37, "inputs": 370000, "BR_pairs": 120000} | {"per_image": 37, "inputs": 370000, "BR_pairs": 120000} | exact_match |
| 273 | sections/3_protocol.tex | 1 | 1 | exact_match |
| 274 | sections/3_protocol.tex | 2 | 2 | exact_match |
| 275 | sections/4_results.tex | {"unit": "forward Conv/Linear MACs"} | {"unit": "forward Conv/Linear MACs"} | exact_match |
| 276 | sections/4_results.tex | {"excludes": "loading/preload/initialization", "includes": "logging/checkpoint"} | {"excludes": "loading/preload/initialization", "includes": "logging/checkpoint"} | exact_match |
| 277 | sections/4_results.tex | {"measurement": "allocated bytes after forward/backward"} | {"measurement": "allocated bytes after forward/backward"} | exact_match |
| 278 | sections/5_diagnosis.tex | {"ids": [3, 15], "cases": 6} | {"ids": [3, 15], "cases": 6} | exact_match |
| 279 | sections/5_diagnosis.tex | {"seed": 17, "magnitude": 4, "per_condition": 2} | {"seed": 17, "magnitude": 4, "per_condition": 2} | exact_match |
| 280 | sections/5_diagnosis.tex | {"datasets": 1, "backbones": 1, "seeds": 3, "epochs": 12} | {"datasets": 1, "backbones": 1, "seeds": 3, "epochs": 12} | exact_match |
| 281 | sections/5_diagnosis.tex | {"tested_epochs": 12, "converged60_estimate": false} | {"tested_epochs": 12, "converged60_estimate": false} | exact_match |
| 282 | sections/A_appendix.tex | {"OS": "macOS26.3", "arch": "arm64", "logical_CPU": 10, "GiB": 24} | {"OS": "macOS-26.3-arm64-arm-64bit-Mach-O", "logical_CPU": 10, "GiB": 24.0, "measured_at": "2026-12-14T10:09:34.675892+00:00", "purpose": "Current host recheck; not a reconstructed historical training-time measurement"} | exact_match |
| 283 | sections/A_appendix.tex | {"Python": "3.13.9", "torch": "2.14.1", "torchvision": "0.29.1"} | {"Python": "3.13.9", "torch": "2.14.1", "torchvision": "0.29.1"} | exact_match |
| 284 | sections/A_appendix.tex | {"mps_built": true, "sandbox_mps_available": false, "training_device": "mps"} | {"mps_built": true, "sandbox_mps_available": false, "training_device": "mps"} | exact_match |
| 285 | sections/A_appendix.tex | {"commit": "676f77f0b4bb0d6e76a9188517f550d60fe4b1e6"} | {"commit": "676f77f0b4bb0d6e76a9188517f550d60fe4b1e6"} | exact_match |
| 286 | Figure1 caption | {"image_id": 0, "right_shift": 4} | {"dx": 4, "dy": 0, "image_id": 0, "interpolation": "nearest", "label": 3, "source": "Official CIFAR-10 test pixels"} | exact_match |
| 287 | Figure2 Black magnitude 1 | {"magnitude": 1, "series": "Black", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [85.1575, 0.23673561202320506], "disagreement_rate": [2.9608333333333334, 0.26902989301067154]} | exact_match |
| 288 | Figure2 Black magnitude 2 | {"magnitude": 2, "series": "Black", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [84.44333333333333, 0.44845103783281515], "disagreement_rate": [4.076666666666666, 0.18881759275378288]} | exact_match |
| 289 | Figure2 Black magnitude 4 | {"magnitude": 4, "series": "Black", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [82.01333333333334, 0.4258251793087533], "disagreement_rate": [6.891666666666667, 0.24857510602096372]} | exact_match |
| 290 | Figure2 Reflect magnitude 1 | {"magnitude": 1, "series": "Reflect", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [84.92166666666667, 0.18142376727797518], "disagreement_rate": [4.118333333333333, 0.20500508123783975]} | exact_match |
| 291 | Figure2 Reflect magnitude 2 | {"magnitude": 2, "series": "Reflect", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [83.94, 0.19715159142141905], "disagreement_rate": [5.452500000000001, 0.3735220877003124]} | exact_match |
| 292 | Figure2 Reflect magnitude 4 | {"magnitude": 4, "series": "Reflect", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [82.13166666666666, 0.3458443773337004], "disagreement_rate": [7.081666666666667, 0.4846734295722569]} | exact_match |
| 293 | Figure2 Pair-CE magnitude 1 | {"magnitude": 1, "series": "Pair-CE", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [85.99166666666667, 0.16756217751429686], "disagreement_rate": [2.3091666666666666, 0.04125631264828855]} | exact_match |
| 294 | Figure2 Pair-CE magnitude 2 | {"magnitude": 2, "series": "Pair-CE", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [85.5725, 0.14699064596088626], "disagreement_rate": [2.853333333333333, 0.04163331998932269]} | exact_match |
| 295 | Figure2 Pair-CE magnitude 4 | {"magnitude": 4, "series": "Pair-CE", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [83.79166666666667, 0.08530582238823703], "disagreement_rate": [4.6925, 0.13506942659240123]} | exact_match |
| 296 | Figure2 Pair-JS magnitude 1 | {"magnitude": 1, "series": "Pair-JS", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [86.44416666666667, 0.1916431144949694], "disagreement_rate": [1.8583333333333332, 0.03538478957593692]} | exact_match |
| 297 | Figure2 Pair-JS magnitude 2 | {"magnitude": 2, "series": "Pair-JS", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [86.05083333333333, 0.20174757330221324], "disagreement_rate": [2.3850000000000002, 0.056347138347923306]} | exact_match |
| 298 | Figure2 Pair-JS magnitude 4 | {"magnitude": 4, "series": "Pair-JS", "plotted": "mean and sampleSD"} | {"both_correct_accuracy": [84.49, 0.2558197607691774], "disagreement_rate": [3.8766666666666665, 0.01876388374866288]} | exact_match |
| 299 | Figure3 caption | {"seed": 17, "magnitude": 4, "rows": 3, "cases": 6} | [{"condition": "success", "rank": "1", "seed": "17", "image_id": "3", "direction": "down", "dx": "0", "dy": "4", "label": "0", "ce_clean": "8", "js_clean": "0", "ce_B": "8", "ce_R": "8", "js_B": "0", "js_R": "0"}, {"condition": "success", "rank": "2", "seed": "17", "image_id": "3", "direction": "left", "dx": "-4", "dy": "0", "label": "0", "ce_clean": "8", "js_clean": "0", "ce_B": "8", "ce_R": "0", "js_B": "0", "js_R": "0"}, {"condition": "regression", "rank": "1", "seed": "17", "image_id": "15", "direction": "down", "dx": "0", "dy": "4", "label": "8", "ce_clean": "8", "js_clean": "8", "ce_B": "8", "ce_R": "8", "js_B": "6", "js_R": "6"}, {"condition": "regression", "rank": "2", "seed": "17", "image_id": "15", "direction": "left", "dx": "-4", "dy": "0", "label": "8", "ce_clean": "8", "js_clean": "8", "ce_B": "8", "ce_R": "8", "js_B": "6", "js_R": "6"}, {"condition": "same_wrong", "rank": "1", "seed": "17", "image_id": "15", "direction": "down", "dx": "0", "dy": "4", "label": "8", "ce_clean": "8", "js_clean": "8", "ce_B": "8", "ce_R": "8", "js_B": "6", "js_R": "6"}, {"condition": "same_wrong", "rank": "2", "seed": "17", "image_id": "15", "direction": "left", "dx": "-4", "dy": "0", "label": "8", "ce_clean": "8", "js_clean": "8", "ce_B": "8", "ce_R": "8", "js_B": "6", "js_R": "6"}] | exact_match |
| 300 | Appendix A.4 rounding rule | two decimal places; ROUND_HALF_UP on exported CSV values | Every cell reconciles within displayed precision; all six formerly ambiguous ties now follow stated half-up rule. Underlying CSV values were not altered. | exact_match |


## Exact claim text and evidence selectors

### Claim 1: generated_results.tex macro PairCEClean

> \newcommand{\PairCEClean}{$86.92 \pm 0.18$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 2: generated_results.tex macro PairJSClean

> \newcommand{\PairJSClean}{$87.23 \pm 0.25$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 3: generated_results.tex macro DeltaClean

> \newcommand{\DeltaClean}{$+0.31 \pm 0.42$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 4: generated_results.tex macro PairCEBothCorrect

> \newcommand{\PairCEBothCorrect}{$85.12 \pm 0.13$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 5: generated_results.tex macro PairJSBothCorrect

> \newcommand{\PairJSBothCorrect}{$85.66 \pm 0.21$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 6: generated_results.tex macro DeltaBothCorrect

> \newcommand{\DeltaBothCorrect}{$+0.54 \pm 0.33$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 7: generated_results.tex macro PairCEDisagreement

> \newcommand{\PairCEDisagreement}{$3.29 \pm 0.06$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 8: generated_results.tex macro PairJSDisagreement

> \newcommand{\PairJSDisagreement}{$2.71 \pm 0.01$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 9: generated_results.tex macro DeltaDisagreement

> \newcommand{\DeltaDisagreement}{$-0.58 \pm 0.06$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 10: generated_results.tex macro PairCESameWrong

> \newcommand{\PairCESameWrong}{$11.60 \pm 0.09$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 11: generated_results.tex macro PairJSSameWrong

> \newcommand{\PairJSSameWrong}{$11.63 \pm 0.22$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 12: generated_results.tex macro DeltaSameWrong

> \newcommand{\DeltaSameWrong}{$+0.04 \pm 0.31$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 13: generated_results.tex macro PairCEBlack

> \newcommand{\PairCEBlack}{$86.53 \pm 0.10$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 14: generated_results.tex macro PairJSBlack

> \newcommand{\PairJSBlack}{$86.81 \pm 0.19$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 15: generated_results.tex macro DeltaBlack

> \newcommand{\DeltaBlack}{$+0.27 \pm 0.29$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 16: generated_results.tex macro PairCEReflect

> \newcommand{\PairCEReflect}{$86.28 \pm 0.13$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 17: generated_results.tex macro PairJSReflect

> \newcommand{\PairJSReflect}{$86.63 \pm 0.25$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 18: generated_results.tex macro DeltaReflect

> \newcommand{\DeltaReflect}{$+0.35 \pm 0.37$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 19: generated_results.tex macro PairCEReplicate

> \newcommand{\PairCEReplicate}{$86.19 \pm 0.19$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 20: generated_results.tex macro PairJSReplicate

> \newcommand{\PairJSReplicate}{$86.46 \pm 0.19$}

Evidence: `results/group_summary.csv; independently checked from results/summary.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 21: generated_results.tex macro DeltaReplicate

> \newcommand{\DeltaReplicate}{$+0.27 \pm 0.35$}

Evidence: `results/paired_summary.csv; independently checked from summary.csv and paired_deltas.csv`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 22: MainResultsTable Black clean_accuracy

> $86.20 \pm 0.37$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 23: MainResultsTable Black both_correct_accuracy

> $83.87 \pm 0.37$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 24: MainResultsTable Black disagreement_rate

> $4.64 \pm 0.23$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 25: MainResultsTable Black same_wrong_rate

> $11.49 \pm 0.26$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 26: MainResultsTable Black training_seconds

> $119.44 \pm 8.75$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 27: MainResultsTable Black mean_epoch_seconds

> $9.92 \pm 0.73$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 28: MainResultsTable Black peak_memory_bytes

> $783.52 \pm 0.00$ \\

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 29: MainResultsTable Reflect clean_accuracy

> $86.98 \pm 0.08$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 30: MainResultsTable Reflect both_correct_accuracy

> $83.66 \pm 0.13$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 31: MainResultsTable Reflect disagreement_rate

> $5.55 \pm 0.22$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 32: MainResultsTable Reflect same_wrong_rate

> $10.78 \pm 0.09$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 33: MainResultsTable Reflect training_seconds

> $119.22 \pm 3.56$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 34: MainResultsTable Reflect mean_epoch_seconds

> $9.90 \pm 0.30$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 35: MainResultsTable Reflect peak_memory_bytes

> $783.52 \pm 0.00$ \\

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 36: MainResultsTable Pair-CE clean_accuracy

> $86.92 \pm 0.18$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 37: MainResultsTable Pair-CE both_correct_accuracy

> $85.12 \pm 0.13$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 38: MainResultsTable Pair-CE disagreement_rate

> $3.29 \pm 0.06$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 39: MainResultsTable Pair-CE same_wrong_rate

> $11.60 \pm 0.09$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 40: MainResultsTable Pair-CE training_seconds

> $249.00 \pm 4.81$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 41: MainResultsTable Pair-CE mean_epoch_seconds

> $20.71 \pm 0.40$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 42: MainResultsTable Pair-CE peak_memory_bytes

> $971.10 \pm 0.00$ \\

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 43: MainResultsTable Pair-JS clean_accuracy

> $87.23 \pm 0.25$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 44: MainResultsTable Pair-JS both_correct_accuracy

> $85.66 \pm 0.21$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 45: MainResultsTable Pair-JS disagreement_rate

> $2.71 \pm 0.01$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 46: MainResultsTable Pair-JS same_wrong_rate

> $11.63 \pm 0.22$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 47: MainResultsTable Pair-JS training_seconds

> $251.29 \pm 8.54$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 48: MainResultsTable Pair-JS mean_epoch_seconds

> $20.90 \pm 0.71$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 49: MainResultsTable Pair-JS peak_memory_bytes

> $971.10 \pm 0.00$ \\

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 50: FillResultsTable Black accuracy_B

> $86.16 \pm 0.30$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 51: FillResultsTable Black accuracy_R

> $85.27 \pm 0.35$

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 52: FillResultsTable Black accuracy_E

> $85.19 \pm 0.32$ \\

Evidence: `results/summary.csv:group=Black`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 53: FillResultsTable Reflect accuracy_B

> $85.39 \pm 0.11$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 54: FillResultsTable Reflect accuracy_R

> $86.34 \pm 0.07$

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 55: FillResultsTable Reflect accuracy_E

> $86.15 \pm 0.16$ \\

Evidence: `results/summary.csv:group=Reflect`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 56: FillResultsTable Pair-CE accuracy_B

> $86.53 \pm 0.10$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 57: FillResultsTable Pair-CE accuracy_R

> $86.28 \pm 0.13$

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 58: FillResultsTable Pair-CE accuracy_E

> $86.19 \pm 0.19$ \\

Evidence: `results/summary.csv:group=Pair-CE`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 59: FillResultsTable Pair-JS accuracy_B

> $86.81 \pm 0.19$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 60: FillResultsTable Pair-JS accuracy_R

> $86.63 \pm 0.25$

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 61: FillResultsTable Pair-JS accuracy_E

> $86.46 \pm 0.19$ \\

Evidence: `results/summary.csv:group=Pair-JS`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 62: Table 2 delta accuracy_B

> $+0.27 \pm 0.29$

Evidence: `results/paired_summary.csv:accuracy_B`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 63: Table 2 delta accuracy_R

> $+0.35 \pm 0.37$

Evidence: `results/paired_summary.csv:accuracy_R`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 64: Table 2 delta accuracy_E

> $+0.27 \pm 0.35$ \\

Evidence: `results/paired_summary.csv:accuracy_E`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 65: Table 3 seed 17 clean_accuracy

> $+0.54$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 66: Table 3 seed 17 both_correct_accuracy

> $+0.74$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 67: Table 3 seed 17 disagreement_rate

> $-0.55$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 68: Table 3 seed 17 same_wrong_rate

> $-0.20$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 69: Table 3 seed 17 accuracy_B

> $+0.48$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 70: Table 3 seed 17 accuracy_R

> $+0.62$

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 71: Table 3 seed 17 accuracy_E

> $+0.52$ \\

Evidence: `results/paired_deltas.csv:seed=17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 72: Table 3 seed 29 clean_accuracy

> $-0.17$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 73: Table 3 seed 29 both_correct_accuracy

> $+0.16$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 74: Table 3 seed 29 disagreement_rate

> $-0.54$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 75: Table 3 seed 29 same_wrong_rate

> $+0.38$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 76: Table 3 seed 29 accuracy_B

> $-0.06$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 77: Table 3 seed 29 accuracy_R

> $-0.07$

Evidence: `results/paired_deltas.csv:seed=29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 78: Table 3 seed 29 accuracy_E

> $-0.13$ \\

Evidence: `results/paired_deltas.csv:seed=29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 79: Table 3 seed 43 clean_accuracy

> $+0.56$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 80: Table 3 seed 43 both_correct_accuracy

> $+0.72$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 81: Table 3 seed 43 disagreement_rate

> $-0.64$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 82: Table 3 seed 43 same_wrong_rate

> $-0.08$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 83: Table 3 seed 43 accuracy_B

> $+0.40$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 84: Table 3 seed 43 accuracy_R

> $+0.51$

Evidence: `results/paired_deltas.csv:seed=43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 85: Table 3 seed 43 accuracy_E

> $+0.43$ \\

Evidence: `results/paired_deltas.csv:seed=43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 86: Table 3 mean clean_accuracy

> $+0.31 \pm 0.42$

Evidence: `results/paired_summary.csv:clean_accuracy`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 87: Table 3 mean both_correct_accuracy

> $+0.54 \pm 0.33$

Evidence: `results/paired_summary.csv:both_correct_accuracy`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 88: Table 3 mean disagreement_rate

> $-0.58 \pm 0.06$

Evidence: `results/paired_summary.csv:disagreement_rate`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 89: Table 3 mean same_wrong_rate

> $+0.04 \pm 0.31$

Evidence: `results/paired_summary.csv:same_wrong_rate`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 90: Table 3 mean accuracy_B

> $+0.27 \pm 0.29$

Evidence: `results/paired_summary.csv:accuracy_B`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 91: Table 3 mean accuracy_R

> $+0.35 \pm 0.37$

Evidence: `results/paired_summary.csv:accuracy_R`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 92: Table 3 mean accuracy_E

> $+0.27 \pm 0.35$ \\

Evidence: `results/paired_summary.csv:accuracy_E`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 93: Table 5 Black seed 17 clean_accuracy

> 85.96

Evidence: `results/summary.csv:black-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 94: Table 5 Black seed 17 both_correct_accuracy

> 83.66

Evidence: `results/summary.csv:black-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 95: Table 5 Black seed 17 disagreement_rate

> 4.90

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 96: Table 5 Black seed 17 same_wrong_rate

> 11.45

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 97: Table 5 Black seed 17 accuracy_B

> 86.13

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 98: Table 5 Black seed 17 accuracy_R

> 85.12

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 99: Table 5 Black seed 17 accuracy_E

> 85.05

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 100: Table 5 Black seed 17 training_seconds

> 111.29

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 101: Table 5 Black seed 17 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:black-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 102: Table 5 Reflect seed 17 clean_accuracy

> 87.05

Evidence: `results/summary.csv:reflect-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 103: Table 5 Reflect seed 17 both_correct_accuracy

> 83.52

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 104: Table 5 Reflect seed 17 disagreement_rate

> 5.80

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 105: Table 5 Reflect seed 17 same_wrong_rate

> 10.68

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 106: Table 5 Reflect seed 17 accuracy_B

> 85.26

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 107: Table 5 Reflect seed 17 accuracy_R

> 86.42

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 108: Table 5 Reflect seed 17 accuracy_E

> 86.24

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 109: Table 5 Reflect seed 17 training_seconds

> 115.46

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 110: Table 5 Reflect seed 17 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:reflect-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 111: Table 5 Pair-CE seed 17 clean_accuracy

> 86.87

Evidence: `results/summary.csv:pair-ce-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 112: Table 5 Pair-CE seed 17 both_correct_accuracy

> 85.08

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 113: Table 5 Pair-CE seed 17 disagreement_rate

> 3.26

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 114: Table 5 Pair-CE seed 17 same_wrong_rate

> 11.66

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 115: Table 5 Pair-CE seed 17 accuracy_B

> 86.46

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 116: Table 5 Pair-CE seed 17 accuracy_R

> 86.23

Evidence: `results/summary.csv:pair-ce-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 117: Table 5 Pair-CE seed 17 accuracy_E

> 86.12

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 118: Table 5 Pair-CE seed 17 training_seconds

> 253.61

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 119: Table 5 Pair-CE seed 17 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-ce-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 120: Table 5 Pair-JS seed 17 clean_accuracy

> 87.41

Evidence: `results/summary.csv:pair-js-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 121: Table 5 Pair-JS seed 17 both_correct_accuracy

> 85.82

Evidence: `results/summary.csv:pair-js-s17`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 122: Table 5 Pair-JS seed 17 disagreement_rate

> 2.72

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 123: Table 5 Pair-JS seed 17 same_wrong_rate

> 11.47

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 124: Table 5 Pair-JS seed 17 accuracy_B

> 86.94

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 125: Table 5 Pair-JS seed 17 accuracy_R

> 86.85

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 126: Table 5 Pair-JS seed 17 accuracy_E

> 86.64

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 127: Table 5 Pair-JS seed 17 training_seconds

> 245.26

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 128: Table 5 Pair-JS seed 17 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-js-s17`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 129: Table 5 Black seed 29 clean_accuracy

> 86.01

Evidence: `results/summary.csv:black-s29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 130: Table 5 Black seed 29 both_correct_accuracy

> 83.66

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 131: Table 5 Black seed 29 disagreement_rate

> 4.58

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 132: Table 5 Black seed 29 same_wrong_rate

> 11.77

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 133: Table 5 Black seed 29 accuracy_B

> 85.88

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 134: Table 5 Black seed 29 accuracy_R

> 85.02

Evidence: `results/summary.csv:black-s29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 135: Table 5 Black seed 29 accuracy_E

> 84.97

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 136: Table 5 Black seed 29 training_seconds

> 118.34

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 137: Table 5 Black seed 29 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:black-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 138: Table 5 Reflect seed 29 clean_accuracy

> 86.98

Evidence: `results/summary.csv:reflect-s29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 139: Table 5 Reflect seed 29 both_correct_accuracy

> 83.75

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 140: Table 5 Reflect seed 29 disagreement_rate

> 5.41

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 141: Table 5 Reflect seed 29 same_wrong_rate

> 10.84

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 142: Table 5 Reflect seed 29 accuracy_B

> 85.45

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 143: Table 5 Reflect seed 29 accuracy_R

> 86.29

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 144: Table 5 Reflect seed 29 accuracy_E

> 86.23

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 145: Table 5 Reflect seed 29 training_seconds

> 119.68

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 146: Table 5 Reflect seed 29 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:reflect-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 147: Table 5 Pair-CE seed 29 clean_accuracy

> 87.12

Evidence: `results/summary.csv:pair-ce-s29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 148: Table 5 Pair-CE seed 29 both_correct_accuracy

> 85.27

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 149: Table 5 Pair-CE seed 29 disagreement_rate

> 3.24

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 150: Table 5 Pair-CE seed 29 same_wrong_rate

> 11.49

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 151: Table 5 Pair-CE seed 29 accuracy_B

> 86.65

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 152: Table 5 Pair-CE seed 29 accuracy_R

> 86.43

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 153: Table 5 Pair-CE seed 29 accuracy_E

> 86.40

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 154: Table 5 Pair-CE seed 29 training_seconds

> 244.02

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 155: Table 5 Pair-CE seed 29 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-ce-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 156: Table 5 Pair-JS seed 29 clean_accuracy

> 86.95

Evidence: `results/summary.csv:pair-js-s29`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 157: Table 5 Pair-JS seed 29 both_correct_accuracy

> 85.43

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 158: Table 5 Pair-JS seed 29 disagreement_rate

> 2.70

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 159: Table 5 Pair-JS seed 29 same_wrong_rate

> 11.88

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 160: Table 5 Pair-JS seed 29 accuracy_B

> 86.59

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 161: Table 5 Pair-JS seed 29 accuracy_R

> 86.36

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 162: Table 5 Pair-JS seed 29 accuracy_E

> 86.27

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 163: Table 5 Pair-JS seed 29 training_seconds

> 261.07

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 164: Table 5 Pair-JS seed 29 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-js-s29`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 165: Table 5 Black seed 43 clean_accuracy

> 86.62

Evidence: `results/summary.csv:black-s43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 166: Table 5 Black seed 43 both_correct_accuracy

> 84.30

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 167: Table 5 Black seed 43 disagreement_rate

> 4.46

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 168: Table 5 Black seed 43 same_wrong_rate

> 11.24

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 169: Table 5 Black seed 43 accuracy_B

> 86.48

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 170: Table 5 Black seed 43 accuracy_R

> 85.67

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 171: Table 5 Black seed 43 accuracy_E

> 85.56

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 172: Table 5 Black seed 43 training_seconds

> 128.69

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 173: Table 5 Black seed 43 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:black-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 174: Table 5 Reflect seed 43 clean_accuracy

> 86.90

Evidence: `results/summary.csv:reflect-s43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 175: Table 5 Reflect seed 43 both_correct_accuracy

> 83.72

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 176: Table 5 Reflect seed 43 disagreement_rate

> 5.45

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 177: Table 5 Reflect seed 43 same_wrong_rate

> 10.83

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 178: Table 5 Reflect seed 43 accuracy_B

> 85.45

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 179: Table 5 Reflect seed 43 accuracy_R

> 86.31

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 180: Table 5 Reflect seed 43 accuracy_E

> 85.97

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 181: Table 5 Reflect seed 43 training_seconds

> 122.53

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 182: Table 5 Reflect seed 43 peak_memory_bytes

> 783.52 \\

Evidence: `results/summary.csv:reflect-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 183: Table 5 Pair-CE seed 43 clean_accuracy

> 86.78

Evidence: `results/summary.csv:pair-ce-s43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 184: Table 5 Pair-CE seed 43 both_correct_accuracy

> 85.01

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 185: Table 5 Pair-CE seed 43 disagreement_rate

> 3.35

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 186: Table 5 Pair-CE seed 43 same_wrong_rate

> 11.63

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 187: Table 5 Pair-CE seed 43 accuracy_B

> 86.49

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 188: Table 5 Pair-CE seed 43 accuracy_R

> 86.18

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 189: Table 5 Pair-CE seed 43 accuracy_E

> 86.04

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 190: Table 5 Pair-CE seed 43 training_seconds

> 249.37

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 191: Table 5 Pair-CE seed 43 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-ce-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 192: Table 5 Pair-JS seed 43 clean_accuracy

> 87.34

Evidence: `results/summary.csv:pair-js-s43`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 193: Table 5 Pair-JS seed 43 both_correct_accuracy

> 85.74

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 194: Table 5 Pair-JS seed 43 disagreement_rate

> 2.71

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 195: Table 5 Pair-JS seed 43 same_wrong_rate

> 11.55

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 196: Table 5 Pair-JS seed 43 accuracy_B

> 86.89

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 197: Table 5 Pair-JS seed 43 accuracy_R

> 86.70

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 198: Table 5 Pair-JS seed 43 accuracy_E

> 86.47

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 199: Table 5 Pair-JS seed 43 training_seconds

> 247.55

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 200: Table 5 Pair-JS seed 43 peak_memory_bytes

> 971.10 \\

Evidence: `results/summary.csv:pair-js-s43`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 201: Table 4 Down both_correct_accuracy

> $+0.62\pm0.31$

Evidence: `results/paired_by_direction.csv:direction=down`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 202: Table 4 Down disagreement_rate

> $-0.55\pm0.23$

Evidence: `results/paired_by_direction.csv:direction=down`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 203: Table 4 Down accuracy_E

> $+0.32\pm0.46$\\

Evidence: `results/paired_by_direction.csv:direction=down`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 204: Table 4 Left both_correct_accuracy

> $+0.45\pm0.30$

Evidence: `results/paired_by_direction.csv:direction=left`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 205: Table 4 Left disagreement_rate

> $-0.40\pm0.15$

Evidence: `results/paired_by_direction.csv:direction=left`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 206: Table 4 Left accuracy_E

> $+0.37\pm0.26$\\

Evidence: `results/paired_by_direction.csv:direction=left`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 207: Table 4 Right both_correct_accuracy

> $+0.65\pm0.30$

Evidence: `results/paired_by_direction.csv:direction=right`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 208: Table 4 Right disagreement_rate

> $-0.74\pm0.02$

Evidence: `results/paired_by_direction.csv:direction=right`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 209: Table 4 Right accuracy_E

> $+0.28\pm0.29$\\

Evidence: `results/paired_by_direction.csv:direction=right`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 210: Table 4 Up both_correct_accuracy

> $+0.46\pm0.43$

Evidence: `results/paired_by_direction.csv:direction=up`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 211: Table 4 Up disagreement_rate

> $-0.62\pm0.07$

Evidence: `results/paired_by_direction.csv:direction=up`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 212: Table 4 Up accuracy_E

> $+0.14\pm0.43$\\

Evidence: `results/paired_by_direction.csv:direction=up`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 213: Section 4.3 magnitude 1 both_correct_accuracy

> The seed-paired both-correct changes at magnitudes 1, 2, and 4 are $+0.45\pm0.32$, $+0.48\pm0.35$, and $+0.70\pm0.34$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=1`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 214: Section 4.3 magnitude 2 both_correct_accuracy

> The seed-paired both-correct changes at magnitudes 1, 2, and 4 are $+0.45\pm0.32$, $+0.48\pm0.35$, and $+0.70\pm0.34$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=2`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 215: Section 4.3 magnitude 4 both_correct_accuracy

> The seed-paired both-correct changes at magnitudes 1, 2, and 4 are $+0.45\pm0.32$, $+0.48\pm0.35$, and $+0.70\pm0.34$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=4`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 216: Section 4.3 magnitude 1 disagreement_rate

> Disagreement changes are $-0.45\pm0.07$, $-0.47\pm0.08$, and $-0.82\pm0.12$ pp, respectively.

Evidence: `results/paired_by_magnitude.csv:magnitude=1`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 217: Section 4.3 magnitude 2 disagreement_rate

> Disagreement changes are $-0.45\pm0.07$, $-0.47\pm0.08$, and $-0.82\pm0.12$ pp, respectively.

Evidence: `results/paired_by_magnitude.csv:magnitude=2`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 218: Section 4.3 magnitude 4 disagreement_rate

> Disagreement changes are $-0.45\pm0.07$, $-0.47\pm0.08$, and $-0.82\pm0.12$ pp, respectively.

Evidence: `results/paired_by_magnitude.csv:magnitude=4`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 219: Section 4.3 magnitude 1 accuracy_E

> Corresponding E accuracy changes are $+0.28\pm0.41$, $+0.20\pm0.38$, and $+0.35\pm0.28$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=1`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 220: Section 4.3 magnitude 2 accuracy_E

> Corresponding E accuracy changes are $+0.28\pm0.41$, $+0.20\pm0.38$, and $+0.35\pm0.28$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=2`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 221: Section 4.3 magnitude 4 accuracy_E

> Corresponding E accuracy changes are $+0.28\pm0.41$, $+0.20\pm0.38$, and $+0.35\pm0.28$ pp.

Evidence: `results/paired_by_magnitude.csv:magnitude=4`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 222: Section 4.3 seed29 up

> However, seed 29's upward marginal changes both-correct by $-0.036667$ pp, disagreement by $-0.686667$ pp, and same-wrong by $+0.723333$ pp.

Evidence: `results/paired_by_direction.csv:seed=29,direction=up`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 223: Section 4.3 post-hoc seed29 left/1

> At left/1, both-correct changes by $-0.14$ pp and disagreement by $+0.40$ pp (same-wrong $-0.26$ pp).

Evidence: `results/posthoc_direction_magnitude.csv:seed=29,direction=left,magnitude=1`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 224: Section 4.3 post-hoc seed29 down/2

> At down/2 and up/2, both-correct changes by $-0.02$ and $-0.29$ pp despite disagreement changes of $-0.18$ and $-0.32$ pp (same-wrong $+0.20$ and $+0.61$ pp).

Evidence: `results/posthoc_direction_magnitude.csv:seed=29,direction=down,magnitude=2`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 225: Section 4.3 post-hoc seed29 up/2

> At down/2 and up/2, both-correct changes by $-0.02$ and $-0.29$ pp despite disagreement changes of $-0.18$ and $-0.32$ pp (same-wrong $+0.20$ and $+0.61$ pp).

Evidence: `results/posthoc_direction_magnitude.csv:seed=29,direction=up,magnitude=2`. Status: **exact_match**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 226: sections/4_results.tex

> The complete, unfiltered table has 36 rows (three seeds by twelve shifts) in \path{results/posthoc_direction_magnitude.csv}; no inference, tuning, or case reselection is involved.

Evidence: `results/posthoc_direction_magnitude.csv`. Status: **exact_match**. 

### Claim 227: sections/4_results.tex

> It contains three seed/shift cells with an adverse primary sign, all in seed 29.

Evidence: `results/posthoc_direction_magnitude.csv`. Status: **exact_match**. All adverse primary-sign cells, no omissions.

### Claim 228: sections/4_results.tex

> All twelve across-seed joint-condition means still retain the pooled primary signs.

Evidence: `results/posthoc_direction_magnitude.csv`. Status: **exact_match**. 

### Claim 229: sections/4_results.tex

> All three-seed magnitude means retain both primary signs, and every seed-by-magnitude marginal does so as well.

Evidence: `results/paired_by_magnitude.csv`. Status: **exact_match**. 

### Claim 230: sections/4_results.tex

> All four direction means also preserve the pooled primary signs (Table~\ref{tab:directions}).

Evidence: `results/paired_by_direction.csv`. Status: **exact_match**. 

### Claim 231: sections/4_results.tex

> The largest mean effects occur at magnitude four in this tested range.

Evidence: `results/paired_by_magnitude.csv`. Status: **exact_match**. 

### Claim 232: sections/4_results.tex

> For E, seed 29 also loses accuracy at magnitudes 1 and 2 and in the down, right, and up marginals; its magnitude-four and left marginals improve.

Evidence: `results/paired_by_magnitude.csv; results/paired_by_direction.csv`. Status: **exact_match**. 

### Claim 233: sections/4_results.tex

> Each seed has increased pooled joint correctness and reduced pooled disagreement (Table~\ref{tab:seed-deltas}).

Evidence: `results/paired_deltas.csv`. Status: **exact_match**. 

### Claim 234: sections/4_results.tex

> Seed 29 loses $0.17$ pp clean accuracy and $0.13$ pp E accuracy; its B and R accuracy also decrease, by approximately $0.06$ pp and $0.07$ pp.

Evidence: `results/paired_deltas.csv`. Status: **exact_match**. Negatives and rounded magnitudes are correct.

### Claim 235: sections/4_results.tex

> Seeds 17 and 43 increase each of these accuracies.

Evidence: `results/paired_deltas.csv`. Status: **exact_match**. 

### Claim 236: sections/4_results.tex

> Seed 29 has a $+0.38$ pp same-wrong change despite a $+0.16$ pp both-correct change.

Evidence: `results/paired_deltas.csv`. Status: **exact_match**. Rounded values correct; no transition-count interpretation is claimed.

### Claim 237: sections/4_results.tex

> For example, Reflect has higher mean clean accuracy than Black but also higher B/R disagreement and slightly lower both-correct accuracy.

Evidence: `results/group_summary.csv`. Status: **exact_match**. 

### Claim 238: sections/4_results.tex

> Both paired groups have higher mean both-correct accuracy and lower disagreement than these references in Table~\ref{tab:main-results}.

Evidence: `results/group_summary.csv`. Status: **exact_match**. Comparisons explicitly acknowledge the doubled transformed-input budget.

### Claim 239: sections/4_results.tex

> The complete campaign processes 540,000 original-image exposures per run.

Evidence: `results/runs/*/metadata.json`. Status: **exact_match**. Counts exact or numerical values rounded at the stated precision.

### Claim 240: sections/4_results.tex

> Black and Reflect each process 540,000 transformed inputs; Pair-CE and Pair-JS each process 1,080,000.

Evidence: `results/runs/*/metadata.json`. Status: **exact_match**. Counts exact or numerical values rounded at the stated precision.

### Claim 241: sections/4_results.tex

> The network has 269,722 parameters and an analytical count of 40.551040 million convolution/linear forward multiply-accumulates per image (\path{research/model_compute.json}).

Evidence: `research/model_compute.json`. Status: **exact_match**. Counts exact or numerical values rounded at the stated precision.

### Claim 242: sections/4_results.tex

> The 12 formal training runs total 2,216.881 seconds.

Evidence: `results/runs/*/metadata.json`. Status: **exact_match**. Counts exact or numerical values rounded at the stated precision.

### Claim 243: sections/4_results.tex

> The mean times are $249.00\pm4.81$ seconds for Pair-CE and $251.29\pm8.54$ seconds for Pair-JS, measured sequentially on the local Apple MPS device.

Evidence: `results/runs/*/metadata.json`. Status: **exact_match**. Seconds, mean/sample SD across three runs; uncontrolled local timings.

### Claim 244: sections/4_results.tex

> It is 783.52 MiB for the single-view runs and 971.10 MiB for the paired runs, as recorded in the compact metadata.

Evidence: `results/runs/*/metadata.json`. Status: **exact_match**. MiB divisor is 2^20; sampled allocator memory is not a true peak.

### Claim 245: Appendix A.1 means

> The training-only population means are $(0.4915135944,0.4823147097,0.4468138380)$ and standard deviations are $(0.2470509270,0.2434797189,0.2615095063)$, in RGB order.

Evidence: `results/provenance/statistics.json`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 246: Appendix A.1 standard deviations

> The training-only population means are $(0.4915135944,0.4823147097,0.4468138380)$ and standard deviations are $(0.2470509270,0.2434797189,0.2615095063)$, in RGB order.

Evidence: `results/provenance/statistics.json`. Status: **rounding_ok**. Recomputed from the complete indicated run/seed set. Nearest displayed precision; no best-seed substitution.

### Claim 247: sections/3_protocol.tex

> We use the official CIFAR-10 data~\citep{krizhevsky2009learning}, with $32\!\times\!32$ RGB images and ten classes.

Evidence: `src/data.py; src/model.py; research/protocol.md`. Status: **exact_match**. RGB dimensions and 10-class head.

### Claim 248: sections/3_protocol.tex

> A stratified split with seed 2026 reserves 500 images per class for validation, leaving 45,000 training images and 5,000 validation images.

Evidence: `results/provenance/split_manifest.csv; results/provenance/statistics.json; src/data.py`. Status: **exact_match**. Manifest counted independently: 500 validation and 4500 training examples in each of 10 classes.

### Claim 249: sections/3_protocol.tex

> The final evaluation uses all 10,000 official test images.

Evidence: `results/summary.csv`. Status: **exact_match**. All twelve summary records have n_images=10000; data origin is the declared official dataset.

### Claim 250: sections/3_protocol.tex

> Let $x\in[0,1]^{3\times32\times32}$ be a float32 image obtained by dividing RGB values by 255.

Evidence: `src/train.py; research/protocol.md`. Status: **exact_match**. Train tensor converted to float32 and divided by 255.

### Claim 251: sections/3_protocol.tex

> We first apply a horizontal flip with probability $0.5$, shared by the paired views.

Evidence: `src/train.py; src/transforms.py`. Status: **exact_match**. Single shared original-ID flip vector uses rng.random()<.5.

### Claim 252: sections/3_protocol.tex

> We then pad four pixels on each side and crop a $32\times32$ window whose top-left origin in the padded image is $(4-d_y,4-d_x)$.

Evidence: `src/transforms.py`. Status: **exact_match**. Gather indices exactly implement stated crop.

### Claim 253: sections/3_protocol.tex

> Training samples $\delta=(d_x,d_y)$ uniformly from the 80 nonzero integer pairs in $[-4,4]^2$, including diagonal displacements.

Evidence: `src/transforms.py; src/train.py`. Status: **exact_match**. 9^2-1=80; uniform integer selection; includes diagonals.

### Claim 254: sections/3_protocol.tex

> R reflects without repeating the boundary pixel, and E repeats that pixel, following the corresponding PyTorch padding operations~\citep{pytorchPad}.

Evidence: `src/transforms.py`. Status: **exact_match**. Delegated to corresponding PyTorch pad modes.

### Claim 255: sections/3_protocol.tex

> Normalization occurs \emph{after} filling and cropping, so B means black before normalization, rather than zero in standardized coordinates.

Evidence: `src/train.py; src/transforms.py`. Status: **exact_match**. Both paired and single paths normalize only after transformation.

### Claim 256: sections/3_protocol.tex

> Every run uses the CIFAR ResNet-20 architecture~\citep{he2016deep}: a $3\times3$ stem, three residual stages with three basic blocks each and widths 16/32/64, global average pooling, and a linear classifier.

Evidence: `src/model.py; research/model_compute.json`. Status: **exact_match**. 20 learned layers from 19 convolution layers plus classifier.

### Claim 257: sections/3_protocol.tex

> Option-A shortcuts use stride-two spatial subsampling and symmetric zero channel padding when dimensions change.

Evidence: `src/model.py`. Status: **exact_match**. Slice subsampling and symmetric F.pad; fixed conv padding1.

### Claim 258: sections/3_protocol.tex

> Convolution weights use Kaiming fan-out initialization, batch-normalization scales/biases start at one/zero, and the classifier uses PyTorch's default initialization.

Evidence: `src/model.py`. Status: **exact_match**. Classifier constructor default remains unchanged.

### Claim 259: sections/3_protocol.tex

> Each batch contains 128 originals, except the final partial batch.

Evidence: `results/runs/*/config.json; src/train.py`. Status: **exact_match**. All configurations batch_size128; final partial batch is retained.

### Claim 260: sections/3_protocol.tex

> Paired views concatenate into up to 256 inputs for a \emph{single} network forward and therefore share the same batch-normalization operation.

Evidence: `src/train.py`. Status: **exact_match**. B/R concatenate along batch axis into one model call.

### Claim 261: sections/3_protocol.tex

> Across groups within each training seed, initial model states, original-image order, flips, and shifts match.

Evidence: `results/runs/*/{metadata,augmentations}.json`. Status: **exact_match**. Directly compared initialization hash and all12 augmentation hashes within every seed.

### Claim 262: sections/3_protocol.tex

> A deterministic per-epoch schedule derived from \texttt{SeedSequence([seed,epoch,2026])} indexes augmentations by original image ID.

Evidence: `src/train.py`. Status: **exact_match**. Deterministic original-ID arrays and image order are included in augmentation digest.

### Claim 263: sections/3_protocol.tex

> Pair-CE uses $\lambda=0$ and Pair-JS uses $\lambda=1$.

Evidence: `research/protocol_lock.json; src/train.py; src/losses.py`. Status: **exact_match**. Two CE terms weighted 1/2; two KLs weighted1/2, classes summed, originals averaged; no detach.

### Claim 264: sections/3_protocol.tex

> Both paired paths compute and log raw JS, including Pair-CE at coefficient zero.

Evidence: `src/losses.py; results/runs/*/epochs.csv`. Status: **exact_match**. Coefficient zero still calls js_divergence and logs nonzero raw JS.

### Claim 265: sections/3_protocol.tex

> Stochastic gradient descent uses initial learning rate $0.1$, momentum $0.9$, and weight decay $0.0005$ on all parameters, including batch-normalization parameters and biases.

Evidence: `src/train.py; results/runs/*/config.json`. Status: **exact_match**. SGD receives model.parameters() without exclusions.

### Claim 266: sections/3_protocol.tex

> PyTorch \texttt{CosineAnnealingLR} uses $T_{\max}=12$ and $\eta_{\min}=0$, stepping after each completed epoch.

Evidence: `src/train.py; results/runs/*/epochs.csv`. Status: **exact_match**. All logged learning rates reproduce .05*(1+cos(pi*(epoch-1)/12)); scheduler steps after each epoch.

### Claim 267: sections/3_protocol.tex

> The seeds are 17, 29, and 43, giving 12 formal runs.

Evidence: `research/protocol_lock.json; results/runs/*/metadata.json`. Status: **exact_match**. All four groups appear for all three seeds.

### Claim 268: sections/3_protocol.tex

> A separate training-only timing pilot led to a uniform reduction from the planned 60 epochs before test access; \path{research/protocol_lock.json} records the fixed 12-epoch campaign.

Evidence: `research/protocol_lock.json`. Status: **exact_match**. Budget reduction recorded before declared test access.

### Claim 269: sections/3_protocol.tex

> All reported models are the last-epoch checkpoints, with no validation/test checkpoint selection or post-test hyperparameter tuning.

Evidence: `research/protocol_lock.json; src/train.py`. Status: **exact_match**. 12 complete epochs and last.pt saving consistent; records are not forensic proof of all external actions.

### Claim 270: sections/3_protocol.tex

> E is absent from training and validation.

Evidence: `src/train.py; research/protocol.md`. Status: **exact_match**. Training supplies only B/R; no validation-driven checkpoint path appears.

### Claim 271: sections/3_protocol.tex

> The twelve displacements are $(\pm a,0)$ and $(0,\pm a)$ for $a\in\{1,2,4\}$.

Evidence: `results/by_magnitude.csv; results/by_direction.csv; research/protocol.md`. Status: **exact_match**. Registered axial grid, not all training diagonal shifts.

### Claim 272: sections/3_protocol.tex

> Clean plus all B/R/E shifts gives 37 inputs per image, 370,000 inputs and 120,000 B/R pairs per model.

Evidence: `results/summary.csv`. Status: **exact_match**. 1+3*12=37; all twelve rows report the same complete counts.

### Claim 273: sections/3_protocol.tex

> These disjoint outcomes exhaust the pairs, so $C+D+W=1$ before display rounding.

Evidence: `results/summary.csv; paper/sections/3_protocol.tex`. Status: **exact_match**. Indicators are disjoint/exhaustive; per-run rates sum to100 within CSV precision.

### Claim 274: sections/3_protocol.tex

> Mean $\pm$ sample standard deviation (SD) uses the three training seeds as replicates, with denominator $3-1$ in the sample variance.

Evidence: `results/summary.csv; results/paired_summary.csv`. Status: **exact_match**. All sample SDs independently recomputed with statistics.stdev; seed is the unit.

### Claim 275: sections/4_results.tex

> This count excludes batch normalization, activation, pooling, loss computation, and backward operations; it is not measured device FLOPs.

Evidence: `research/model_compute.json`. Status: **exact_match**. Sum of layer MAC counts is40551040; not FLOPs/backward/device benchmark.

### Claim 276: sections/4_results.tex

> Time excludes data loading, preloading, and initialization but includes logging and checkpoint writes.

Evidence: `src/train.py`. Status: **exact_match**. Start set after preload/model/metadata setup; final stop after epoch logs and writes.

### Claim 277: sections/4_results.tex

> Memory is the maximum observed MPS allocated bytes sampled after forward and backward, including resident training data.

Evidence: `src/train.py; results/runs/*/metadata.json`. Status: **exact_match**. Resident image tensor exists before observations; no true peak claim.

### Claim 278: sections/5_diagnosis.tex

> These rules select only original IDs 3 and 15 across the six displayed cases, with repeated shifts of the same originals.

Evidence: `results/cases.csv; results/figures_provenance.json`. Status: **exact_match**. All six rows inspected; regression and same_wrong repeat the two ID15 shifts.

### Claim 279: sections/5_diagnosis.tex

> Figure~\ref{fig:cases} follows the pre-evaluation selection rule for seed 17 and magnitude four.

Evidence: `git:0f072d09bf9fbddbea389cf251c75d83a148ca8d:research/protocol.md; results/cases.csv`. Status: **exact_match**. Locked commit protocol states fixed seed/magnitude and first2 image-ID/direction cases; direction ordering realized as down,left,right,up.

### Claim 280: sections/5_diagnosis.tex

> The evidence concerns one dataset, one small backbone, three seeds, and an exploratory 12-epoch budget fixed before test access.

Evidence: `research/protocol_lock.json; src/model.py; results/summary.csv`. Status: **exact_match**. Scope matches full reported campaign; no broader robustness/causal-feature claim.

### Claim 281: sections/5_diagnosis.tex

> It does not estimate converged 60-epoch behavior.

Evidence: `research/protocol_lock.json; results/runs/*/epochs.csv`. Status: **exact_match**. Limitation correctly states absent long-budget evidence.

### Claim 282: sections/A_appendix.tex

> The campaign uses the existing macOS 26.3 Apple arm64 environment with ten logical CPU cores and 24 GiB unified memory.

Evidence: `research/environment.md; research/environment_sandbox.json; results/runs/*/metadata.json; research/host_environment.json`. Status: **exact_match**. OS/architecture in run records; CPU/memory setup declaration separately corroborated by current host environment record when present.

### Claim 283: sections/A_appendix.tex

> The validated interpreter is Python 3.13.9; PyTorch is 2.14.1 and torchvision is 0.29.1.

Evidence: `research/environment_sandbox.json; research/package_origin.json`. Status: **exact_match**. Exact versions match stored setup records; torch also in every run metadata.

### Claim 284: sections/A_appendix.tex

> The sandbox environment does not expose Metal; the host smoke record and run metadata distinguish that restriction from the actual training device.

Evidence: `research/environment_sandbox.json; research/mps_kernel_smoke.json; results/runs/*/metadata.json`. Status: **exact_match**. Distinguishes sandbox limitation from actual recorded run device.

### Claim 285: sections/A_appendix.tex

> The upstream version is commit \texttt{676f77f0b4bb0d6e76a9188517f550d60fe4b1e6}; actual operations, inputs, outputs, and limitations are recorded in \path{research/aris_log.md}.

Evidence: `research/environment.md`. Status: **exact_match**. Workflow/third-party provenance declared at setup; not empirical classification evidence.

### Claim 286: Figure1 caption

> \caption{Identical input translation with different fills. The original CIFAR-10 test image 0 and the same four-pixel right shift with black (B), reflect (R), or replicate (E) fill share every retained pixel. Red dashed outlines mark the newly exposed columns. All images show actual pixels with nearest-neighbor display.}

Evidence: `results/figures_provenance.json; rendered PDF page2`. Status: **exact_match**. Actual image strip geometry and labels visually inspected.

### Claim 287: Figure2 Black magnitude 1

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 288: Figure2 Black magnitude 2

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 289: Figure2 Black magnitude 4

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 290: Figure2 Reflect magnitude 1

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 291: Figure2 Reflect magnitude 2

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 292: Figure2 Reflect magnitude 4

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 293: Figure2 Pair-CE magnitude 1

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 294: Figure2 Pair-CE magnitude 2

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 295: Figure2 Pair-CE magnitude 4

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 296: Figure2 Pair-JS magnitude 1

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 297: Figure2 Pair-JS magnitude 2

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 298: Figure2 Pair-JS magnitude 4

> \caption{Disagreement between black-fill (B) and reflect-fill (R) predictions (left) and both-correct accuracy (right). Each magnitude contains 40,000 matched image/shift pairs per model (10,000 images, four directions), weighted equally. Marker shapes and line styles distinguish training groups in grayscale. Markers are means over three training seeds; error bars are sample standard deviations over seeds, not confidence intervals or uncertainty from treating shifts as independent images.}

Evidence: `results/by_magnitude.csv`. Status: **exact_match**. Source series and error-bar direction/ranges visually consistent; no claim of exact pixel-level coordinate extraction.

### Claim 299: Figure3 caption

> \caption{Registered seed-17 examples at four-pixel shifts. Each triplet shows an original and its matched B/R views. Success, regression, and same-wrong conditions are defined before evaluation, selecting the first two image/shift combinations by image ID and then down/left/right/up. This selects repeated IDs; regression and same-wrong conditions overlap here and display the same two ID-15 shifts. The panels diagnose possible outcomes and do not estimate their prevalence. CE and JS denote Pair-CE and Pair-JS.}

Evidence: `results/cases.csv; results/figures_provenance.json; rendered PDF page7`. Status: **exact_match**. All displayed class IDs/names and CE/JS outcomes agree with six case rows; overlapping categories disclosed.

### Claim 300: Appendix A.4 rounding rule

> Generated result tables round decimal CSV values to two places using round-half-up; all metric calculations use unrounded values. The companion files supply the following selectors for numerical statements:

Evidence: `results/*.csv; paper/generated_results.tex`. Status: **exact_match**. Display rule only; calculations retain unrounded values.


## Public export path convention

Path-normalization only: all public input paths resolve from the project root. Cached primary inputs were copied byte-for-byte to `paper/audit_inputs/`; original local audit records are retained separately. The 112 SHA256 values, all claim values, verdict and quality score are unchanged.
