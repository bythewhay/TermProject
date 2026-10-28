# Analysis summary

Run directories: runs/pilot-02/run-2. Runs: 2. 60 tasks, 900 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 19 | 13 | 0.6842 | 0.6842 | 0.6842 to 0.6842 | 736.4 | 736.4 | 736.4 to 736.4 | 367.9 | 367.9 | 367.9 to 367.9 | 4.229 | 4.229 | 4.229 to 4.229 | 2.308 | 2.308 | 2.308 to 2.308 | 0 | 0 | 0 to 0 |
| baseline | C0 | mbpp | 41 | 27 | 0.6585 | 0.6585 | 0.6585 to 0.6585 | 391.3 | 391.3 | 391.3 to 391.3 | 191.7 | 191.7 | 191.7 to 191.7 | 2.754 | 2.754 | 2.754 to 2.754 | 1.225 | 1.225 | 1.225 to 1.225 | 0 | 0 | 0 to 0 |
| baseline | C0 | combined | 60 | 40 | 0.6667 | 0.6667 | 0.6667 to 0.6667 | 503.5 | 503.5 | 503.5 to 503.5 | 248.9 | 248.9 | 248.9 to 248.9 | 3.233 | 3.233 | 3.233 to 3.233 | 1.568 | 1.568 | 1.568 to 1.568 | 0 | 0 | 0 to 0 |
| baseline | A | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 2.884 | 2.884 | 2.884 to 2.884 | 0 | 0 | 0 to 0 |
| baseline | A | mbpp | 41 | 5 | 0.122 | 0.122 | 0.122 to 0.122 | 1933 | 1933 | 1933 to 1933 | 771.8 | 771.8 | 771.8 to 771.8 | 13.54 | 13.54 | 13.54 to 13.54 | 2.353 | 2.353 | 2.353 to 2.353 | 0 | 0 | 0 to 0 |
| baseline | A | combined | 60 | 5 | 0.08333 | 0.08333 | 0.08333 to 0.08333 | 3410 | 3410 | 3410 to 3410 | 1393 | 1393 | 1393 to 1393 | 21.97 | 21.97 | 21.97 to 21.97 | 2.521 | 2.521 | 2.521 to 2.521 | 0 | 0 | 0 to 0 |
| baseline | B | humaneval | 19 | 4 | 0.2105 | 0.2105 | 0.2105 to 0.2105 | 3157 | 3157 | 3157 to 3157 | 1238 | 1238 | 1238 to 1238 | 15.81 | 15.81 | 15.81 to 15.81 | 3.294 | 3.294 | 3.294 to 3.294 | 0 | 0 | 0 to 0 |
| baseline | B | mbpp | 41 | 17 | 0.4146 | 0.4146 | 0.4146 to 0.4146 | 1267 | 1267 | 1267 to 1267 | 466.4 | 466.4 | 466.4 to 466.4 | 7.486 | 7.486 | 7.486 to 7.486 | 2.768 | 2.768 | 2.768 to 2.768 | 0 | 0 | 0 to 0 |
| baseline | B | combined | 60 | 21 | 0.35 | 0.35 | 0.35 to 0.35 | 1627 | 1627 | 1627 to 1627 | 613.3 | 613.3 | 613.3 to 613.3 | 9.071 | 9.071 | 9.071 to 9.071 | 2.934 | 2.934 | 2.934 to 2.934 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.346 | 1.346 | 1.346 to 1.346 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.958 | 3.958 | 3.958 to 3.958 | 1.341 | 1.341 | 1.341 to 1.341 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.659 | 5.659 | 5.659 to 5.659 | 1.342 | 1.342 | 1.342 to 1.342 | 0 | 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 19 | 4 | 0.2105 | 0.2105 | 0.2105 to 0.2105 | 1283 | 1283 | 1283 to 1283 | 434.8 | 434.8 | 434.8 to 434.8 | 8.618 | 8.618 | 8.618 to 8.618 | 1.761 | 1.761 | 1.761 to 1.761 | 0 | 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 41 | 19 | 0.4634 | 0.4634 | 0.4634 to 0.4634 | 1524 | 1524 | 1524 to 1524 | 1089 | 1089 | 1089 to 1089 | 13.76 | 13.76 | 13.76 to 13.76 | 5.959 | 5.959 | 5.959 to 5.959 | 0.02439 | 0.02439 | 0.02439 to 0.02439 |
| baseline | B_oracle | combined | 60 | 23 | 0.3833 | 0.3833 | 0.3833 to 0.3833 | 1482 | 1482 | 1482 to 1482 | 975.3 | 975.3 | 975.3 to 975.3 | 12.86 | 12.86 | 12.86 to 12.86 | 4.63 | 4.63 | 4.63 to 4.63 | 0.01667 | 0.01667 | 0.01667 to 0.01667 |
| few-shot | C0 | humaneval | 19 | 13 | 0.6842 | 0.6842 | 0.6842 to 0.6842 | 1256 | 1256 | 1256 to 1256 | 144.8 | 144.8 | 144.8 to 144.8 | 2.499 | 2.499 | 2.499 to 2.499 | 1.164 | 1.164 | 1.164 to 1.164 | 0 | 0 | 0 to 0 |
| few-shot | C0 | mbpp | 41 | 25 | 0.6098 | 0.6098 | 0.6098 to 0.6098 | 1215 | 1215 | 1215 to 1215 | 166.1 | 166.1 | 166.1 to 166.1 | 2.76 | 2.76 | 2.76 to 2.76 | 1.123 | 1.123 | 1.123 to 1.123 | 0 | 0 | 0 to 0 |
| few-shot | C0 | combined | 60 | 38 | 0.6333 | 0.6333 | 0.6333 to 0.6333 | 1229 | 1229 | 1229 to 1229 | 158.8 | 158.8 | 158.8 to 158.8 | 2.671 | 2.671 | 2.671 to 2.671 | 1.136 | 1.136 | 1.136 to 1.136 | 0 | 0 | 0 to 0 |
| few-shot | A | humaneval | 19 | 1 | 0.05263 | 0.05263 | 0.05263 to 0.05263 | 1.443e+04 | 1.443e+04 | 1.443e+04 to 1.443e+04 | 1259 | 1259 | 1259 to 1259 | 28.49 | 28.49 | 28.49 to 28.49 | 2.239 | 2.239 | 2.239 to 2.239 | 0 | 0 | 0 to 0 |
| few-shot | A | mbpp | 41 | 5 | 0.122 | 0.122 | 0.122 to 0.122 | 5569 | 5569 | 5569 to 5569 | 570.2 | 570.2 | 570.2 to 570.2 | 12.63 | 12.63 | 12.63 to 12.63 | 2.229 | 2.229 | 2.229 to 2.229 | 0 | 0 | 0 to 0 |
| few-shot | A | combined | 60 | 6 | 0.1 | 0.1 | 0.1 to 0.1 | 7046 | 7046 | 7046 to 7046 | 685 | 685 | 685 to 685 | 15.27 | 15.27 | 15.27 to 15.27 | 2.232 | 2.232 | 2.232 to 2.232 | 0 | 0 | 0 to 0 |
| few-shot | B | humaneval | 19 | 11 | 0.5789 | 0.5789 | 0.5789 to 0.5789 | 2749 | 2749 | 2749 to 2749 | 273.6 | 273.6 | 273.6 to 273.6 | 4.759 | 4.759 | 4.759 to 4.759 | 2.786 | 2.786 | 2.786 to 2.786 | 0 | 0 | 0 to 0 |
| few-shot | B | mbpp | 41 | 27 | 0.6585 | 0.6585 | 0.6585 to 0.6585 | 2325 | 2325 | 2325 to 2325 | 256.8 | 256.8 | 256.8 to 256.8 | 4.482 | 4.482 | 4.482 to 4.482 | 2.836 | 2.836 | 2.836 to 2.836 | 0 | 0 | 0 to 0 |
| few-shot | B | combined | 60 | 38 | 0.6333 | 0.6333 | 0.6333 to 0.6333 | 2448 | 2448 | 2448 to 2448 | 261.7 | 261.7 | 261.7 to 261.7 | 4.562 | 4.562 | 4.562 to 4.562 | 2.82 | 2.82 | 2.82 to 2.82 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.346 | 1.346 | 1.346 to 1.346 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.958 | 3.958 | 3.958 to 3.958 | 1.341 | 1.341 | 1.341 to 1.341 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.659 | 5.659 | 5.659 to 5.659 | 1.342 | 1.342 | 1.342 to 1.342 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 19 | 12 | 0.6316 | 0.6316 | 0.6316 to 0.6316 | 1321 | 1321 | 1321 to 1321 | 145.2 | 145.2 | 145.2 to 145.2 | 3.21 | 3.21 | 3.21 to 3.21 | 1.89 | 1.89 | 1.89 to 1.89 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 41 | 29 | 0.7073 | 0.7073 | 0.7073 to 0.7073 | 1227 | 1227 | 1227 to 1227 | 144.9 | 144.9 | 144.9 to 144.9 | 3.495 | 3.495 | 3.495 to 3.495 | 1.99 | 1.99 | 1.99 to 1.99 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | combined | 60 | 41 | 0.6833 | 0.6833 | 0.6833 to 0.6833 | 1254 | 1254 | 1254 to 1254 | 145 | 145 | 145 to 145 | 3.412 | 3.412 | 3.412 to 3.412 | 1.958 | 1.958 | 1.958 to 1.958 | 0 | 0 | 0 to 0 |
| thinking | C0 | humaneval | 19 | 11 | 0.5789 | 0.5789 | 0.5789 to 0.5789 | 7649 | 7649 | 7649 to 7649 | 7221 | 7221 | 7221 to 7221 | 68.93 | 68.93 | 68.93 to 68.93 | 39.37 | 39.37 | 39.37 to 39.37 | 0.05263 | 0.05263 | 0.05263 to 0.05263 |
| thinking | C0 | mbpp | 41 | 31 | 0.7561 | 0.7561 | 0.7561 to 0.7561 | 3250 | 3250 | 3250 to 3250 | 3081 | 3081 | 3081 to 3081 | 28.59 | 28.59 | 28.59 to 28.59 | 21.03 | 21.03 | 21.03 to 21.03 | 0 | 0 | 0 to 0 |
| thinking | C0 | combined | 60 | 42 | 0.7 | 0.7 | 0.7 to 0.7 | 4402 | 4402 | 4402 to 4402 | 4165 | 4165 | 4165 to 4165 | 39.16 | 39.16 | 39.16 to 39.16 | 26.84 | 26.84 | 26.84 to 26.84 | 0.01667 | 0.01667 | 0.01667 to 0.01667 |
| thinking | A | humaneval | 19 | 1 | 0.05263 | 0.05263 | 0.05263 to 0.05263 | 5.049e+04 | 5.049e+04 | 5.049e+04 to 5.049e+04 | 4.628e+04 | 4.628e+04 | 4.628e+04 to 4.628e+04 | 440.4 | 440.4 | 440.4 to 440.4 | 23.9 | 23.9 | 23.9 to 23.9 | 0 | 0 | 0 to 0 |
| thinking | A | mbpp | 41 | 6 | 0.1463 | 0.1463 | 0.1463 to 0.1463 | 1.27e+04 | 1.27e+04 | 1.27e+04 to 1.27e+04 | 1.176e+04 | 1.176e+04 | 1.176e+04 to 1.176e+04 | 110 | 110 | 110 to 110 | 16.8 | 16.8 | 16.8 to 16.8 | 0 | 0 | 0 to 0 |
| thinking | A | combined | 60 | 7 | 0.1167 | 0.1167 | 0.1167 to 0.1167 | 1.81e+04 | 1.81e+04 | 1.81e+04 to 1.81e+04 | 1.669e+04 | 1.669e+04 | 1.669e+04 to 1.669e+04 | 157.2 | 157.2 | 157.2 to 157.2 | 19.05 | 19.05 | 19.05 to 19.05 | 0 | 0 | 0 to 0 |
| thinking | B | humaneval | 19 | 13 | 0.6842 | 0.6842 | 0.6842 to 0.6842 | 8622 | 8622 | 8622 to 8622 | 8044 | 8044 | 8044 to 8044 | 75.16 | 75.16 | 75.16 to 75.16 | 51.29 | 51.29 | 51.29 to 51.29 | 0 | 0 | 0 to 0 |
| thinking | B | mbpp | 41 | 23 | 0.561 | 0.561 | 0.561 to 0.561 | 7311 | 7311 | 7311 to 7311 | 6731 | 6731 | 6731 to 6731 | 62.11 | 62.11 | 62.11 to 62.11 | 34.76 | 34.76 | 34.76 to 34.76 | 0 | 0 | 0 to 0 |
| thinking | B | combined | 60 | 36 | 0.6 | 0.6 | 0.6 to 0.6 | 7784 | 7784 | 7784 to 7784 | 7205 | 7205 | 7205 to 7205 | 66.82 | 66.82 | 66.82 to 66.82 | 40 | 40 | 40 to 40 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.346 | 1.346 | 1.346 to 1.346 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.958 | 3.958 | 3.958 to 3.958 | 1.341 | 1.341 | 1.341 to 1.341 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.659 | 5.659 | 5.659 to 5.659 | 1.342 | 1.342 | 1.342 to 1.342 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 19 | 7 | 0.3684 | 0.3684 | 0.3684 to 0.3684 | 8551 | 8551 | 8551 to 8551 | 8077 | 8077 | 8077 to 8077 | 75.6 | 75.6 | 75.6 to 75.6 | 27.71 | 27.71 | 27.71 to 27.71 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 41 | 28 | 0.6829 | 0.6829 | 0.6829 to 0.6829 | 4098 | 4098 | 4098 to 4098 | 3809 | 3809 | 3809 to 3809 | 36.43 | 36.43 | 36.43 to 36.43 | 24.4 | 24.4 | 24.4 to 24.4 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | combined | 60 | 35 | 0.5833 | 0.5833 | 0.5833 to 0.5833 | 4989 | 4989 | 4989 to 4989 | 4663 | 4663 | 4663 to 4663 | 44.26 | 44.26 | 44.26 to 44.26 | 25.45 | 25.45 | 25.45 to 25.45 | 0 | 0 | 0 to 0 |

## Tokens by kind

Totals, and the median over tasks of a task's mean over its runs.

| configuration | condition | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|
| baseline | C0 | 10181 | 0 | 9958 | 137 | 0 | 131.5 |
| baseline | A | 10087 | 0 | 6965 | 145 | 0 | 94.5 |
| baseline | B | 21280 | 0 | 12880 | 335.5 | 0 | 195.5 |
| baseline | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| baseline | B_oracle | 11649 | 0 | 22432 | 180.5 | 0 | 85.5 |
| few-shot | C0 | 40661 | 0 | 6036 | 645 | 0 | 88 |
| few-shot | A | 38167 | 0 | 4110 | 613 | 0 | 59.5 |
| few-shot | B | 83083 | 0 | 9943 | 1368 | 0 | 142.5 |
| few-shot | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| few-shot | B_oracle | 45489 | 0 | 5944 | 744.5 | 0 | 87 |
| thinking | C0 | 9941 | 166975 | 7965 | 133 | 1936 | 121.5 |
| thinking | A | 9847 | 110611 | 6218 | 141 | 1118 | 84 |
| thinking | B | 20844 | 246253 | 13134 | 331 | 3150 | 177.5 |
| thinking | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| thinking | B_oracle | 11409 | 156251 | 6948 | 176.5 | 2352 | 90 |

## Tokens by stage (per call)

Each condition's tokens split into its LLM calls, as totals and per-task medians.

| configuration | condition | call | calls | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | C0 | 60 | 10181 | 0 | 9958 | 137 | 0 | 131.5 |
| baseline | A | S1 | 60 | 10087 | 0 | 6965 | 145 | 0 | 94.5 |
| baseline | B | S1 | 60 | 10087 | 0 | 6965 | 145 | 0 | 94.5 |
| baseline | B | B | 60 | 11193 | 0 | 5915 | 180.5 | 0 | 88 |
| baseline | B_oracle | BO | 60 | 11649 | 0 | 22432 | 180.5 | 0 | 85.5 |
| few-shot | C0 | C0 | 60 | 40661 | 0 | 6036 | 645 | 0 | 88 |
| few-shot | A | S1 | 60 | 38167 | 0 | 4110 | 613 | 0 | 59.5 |
| few-shot | B | S1 | 60 | 38167 | 0 | 4110 | 613 | 0 | 59.5 |
| few-shot | B | B | 60 | 44916 | 0 | 5833 | 742 | 0 | 83 |
| few-shot | B_oracle | BO | 60 | 45489 | 0 | 5944 | 744.5 | 0 | 87 |
| thinking | C0 | C0 | 60 | 9941 | 166975 | 7965 | 133 | 1936 | 121.5 |
| thinking | A | S1 | 60 | 9847 | 110611 | 6218 | 141 | 1118 | 84 |
| thinking | B | S1 | 60 | 9847 | 110611 | 6218 | 141 | 1118 | 84 |
| thinking | B | B | 60 | 10997 | 135642 | 6916 | 177 | 1936 | 93 |
| thinking | B_oracle | BO | 60 | 11409 | 156251 | 6948 | 176.5 | 2352 | 90 |

## Time by stage

Test seconds are measured but not charged; every other stage is charged.

| configuration | condition | prefill total s | decode total s | annotation total s | transpile total s | compile total s | test total s | prefill mean s per attempt | decode mean s per attempt | annotation mean s per attempt | transpile mean s per attempt | compile mean s per attempt | test mean s per attempt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 2.78 | 85 | 0 | 0 | 41.56 | 2.662 | 0.04633 | 1.417 | 0 | 0 | 0.6927 | 0.04436 |
| baseline | A | 2.778 | 59.17 | 23.77 | 6.991 | 17.15 | 0.5696 | 0.04629 | 0.9862 | 0.3962 | 0.1165 | 0.2858 | 0.009493 |
| baseline | B | 5.704 | 109.5 | 23.77 | 0 | 51.55 | 1.467 | 0.09507 | 1.824 | 0.3962 | 0 | 0.8592 | 0.02445 |
| baseline | A_oracle | 0 | 0 | 24.26 | 6.996 | 14.02 | 0.1555 | 0 | 0 | 0.4044 | 0.1166 | 0.2336 | 0.002592 |
| baseline | B_oracle | 3.036 | 219.2 | 24.26 | 0 | 49.33 | 0.8021 | 0.05059 | 3.654 | 0.4044 | 0 | 0.8221 | 0.01337 |
| few-shot | C0 | 9.559 | 52.07 | 0 | 0 | 39.85 | 12.04 | 0.1593 | 0.8679 | 0 | 0 | 0.6642 | 0.2006 |
| few-shot | A | 8.992 | 35.28 | 23.69 | 6.996 | 16.68 | 0.5892 | 0.1499 | 0.5879 | 0.3948 | 0.1166 | 0.2781 | 0.00982 |
| few-shot | B | 19.33 | 85.84 | 23.69 | 0 | 44.52 | 2.305 | 0.3221 | 1.431 | 0.3948 | 0 | 0.7419 | 0.03841 |
| few-shot | A_oracle | 0 | 0 | 24.26 | 6.996 | 14.02 | 0.1555 | 0 | 0 | 0.4044 | 0.1166 | 0.2336 | 0.002592 |
| few-shot | B_oracle | 10.51 | 51.56 | 24.26 | 0 | 53.56 | 1.684 | 0.1751 | 0.8593 | 0.4044 | 0 | 0.8926 | 0.02807 |
| thinking | C0 | 2.719 | 1600 | 0 | 0 | 41.85 | 3.864 | 0.04532 | 26.67 | 0 | 0 | 0.6975 | 0.0644 |
| thinking | A | 2.712 | 1052 | 23.59 | 6.991 | 15.15 | 0.4907 | 0.04519 | 17.53 | 0.3932 | 0.1165 | 0.2525 | 0.008179 |
| thinking | B | 5.617 | 2327 | 23.59 | 0 | 49.3 | 1.896 | 0.09362 | 38.79 | 0.3932 | 0 | 0.8216 | 0.0316 |
| thinking | A_oracle | 0 | 0 | 24.26 | 6.996 | 14.02 | 0.1555 | 0 | 0 | 0.4044 | 0.1166 | 0.2336 | 0.002592 |
| thinking | B_oracle | 3.001 | 1468 | 24.26 | 0 | 53.97 | 1.317 | 0.05001 | 24.46 | 0.4044 | 0 | 0.8995 | 0.02195 |

## Tasks never solved (any condition, configuration or run)

For hand inspection (§4.1). Known issues come from harness_validation.csv and reference_check.csv when they exist.

| task | source | attempts | failure steps | known issues |
|---|---|---|---|---|
| HumanEval_92_any_int | humaneval | 15 | compile_error, failed_test | asserts contradict each other, HumanEval-X solution rejected |
| mbpp_640_remove_parenthesis | mbpp | 15 | compile_error, failed_test | no |
| mbpp_783_rgb_to_hsv | mbpp | 15 | compile_error, failed_test | reference fails its Python tests |

## Stage-1 pass rate

Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure.

| configuration | stage-1 attempts | Python ran | Python passed | pass rate | pass rate, per run | pass rate, range |
|---|---|---|---|---|---|---|
| baseline | 60 | 60 | 44 | 0.7333 | 0.7333 | 0.7333 to 0.7333 |
| few-shot | 60 | 60 | 44 | 0.7333 | 0.7333 | 0.7333 to 0.7333 |
| thinking | 60 | 60 | 49 | 0.8167 | 0.8167 | 0.8167 to 0.8167 |

## Support rate

Share of py2many runs that produced C++, for the reference and for stage-1 inputs.

| input | configuration | transpiles | ok | support rate | rejections by reason |
|---|---|---|---|---|---|
| S1 | baseline | 60 | 41 | 0.6833 | failed: 19 |
| S1 | few-shot | 60 | 39 | 0.65 | failed: 21 |
| S1 | thinking | 60 | 35 | 0.5833 | failed: 25 |
| reference | - | 60 | 40 | 0.6667 | failed: 20 |

## Annotation status

RightTyper outcome on the reference and on stage-1 inputs; missing > 0 counts inputs that still lack an annotation.

| input | configuration | annotations | annotated | unannotated | missing > 0 | unannotated by reason |
|---|---|---|---|---|---|---|
| S1 | baseline | 60 | 60 | 0 | 0 |  |
| S1 | few-shot | 60 | 60 | 0 | 0 |  |
| S1 | thinking | 60 | 60 | 0 | 0 |  |
| reference | - | 60 | 60 | 0 | 0 |  |

## Adapter diagnostic

C++ that failed to compile: how much compiled on its own.

| condition | configuration | compile errors | standalone compiles, adapted TU fails | standalone also fails | not diagnosed |
|---|---|---|---|---|---|
| A | baseline | 32 | 0 | 32 | 0 |
| A | few-shot | 29 | 0 | 29 | 0 |
| A | thinking | 25 | 0 | 25 | 0 |
| A_oracle | - | 32 | 0 | 32 | 0 |
| B | baseline | 30 | 0 | 0 | 30 |
| B | few-shot | 9 | 0 | 0 | 9 |
| B | thinking | 13 | 0 | 0 | 13 |
| B_oracle | baseline | 33 | 0 | 0 | 33 |
| B_oracle | few-shot | 11 | 0 | 0 | 11 |
| B_oracle | thinking | 19 | 0 | 0 | 19 |
| C0 | baseline | 4 | 0 | 0 | 4 |
| C0 | few-shot | 10 | 0 | 0 | 10 |
| C0 | thinking | 3 | 0 | 0 | 3 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | True | 5 | 960 |
| baseline | A | True | False | 39 | 11365 |
| baseline | A | False | False | 16 | 4727 |
| baseline | B | True | True | 20 | 10224 |
| baseline | B | True | False | 24 | 14082 |
| baseline | B | False | True | 1 | 587 |
| baseline | B | False | False | 15 | 9267 |
| few-shot | A | True | True | 6 | 3917 |
| few-shot | A | True | False | 38 | 26829 |
| few-shot | A | False | False | 16 | 11531 |
| few-shot | B | True | True | 36 | 55079 |
| few-shot | B | True | False | 8 | 12119 |
| few-shot | B | False | True | 2 | 3164 |
| few-shot | B | False | False | 14 | 22664 |
| thinking | A | True | True | 7 | 8338 |
| thinking | A | True | False | 42 | 74492 |
| thinking | A | False | False | 11 | 43846 |
| thinking | B | True | True | 36 | 144979 |
| thinking | B | True | False | 13 | 55929 |
| thinking | B | False | False | 11 | 79323 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 16 | 0.0625 |
| few-shot | 16 | 0.125 |
| thinking | 11 | 0 |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 0.6842 | 0.7895 | -0.1053 | -0.2632 | 0 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 736.4 | 492.5 | 243.9 | 98.93 | 616.1 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 367.9 | 207.1 | 160.9 | 78.82 | 358.9 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 3.251 | 1.838 | 1.412 | 0.683 | 3.192 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 503.8 | 388.8 | 115.1 | 64.52 | 188.7 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 251.7 | 163.5 | 88.26 | 54.63 | 133.3 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 2.224 | 1.451 | 0.7728 | 0.4744 | 1.177 | 19 | 13 | 15 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6585 | 0.7073 | -0.04878 | -0.1707 | 0.07317 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 391.3 | 333.3 | 58.06 | -8.252 | 146 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 191.7 | 133.1 | 58.6 | 25.65 | 109.2 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.686 | 1.185 | 0.5004 | 0.2151 | 0.9418 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 257.7 | 235.7 | 21.98 | 11.9 | 32.71 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 126.2 | 94.12 | 32.1 | 22.61 | 42.37 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.11 | 0.8384 | 0.2717 | 0.1902 | 0.3593 | 41 | 27 | 29 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.6667 | 0.7333 | -0.06667 | -0.1667 | 0.01667 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 503.5 | 387.5 | 115.9 | 46.22 | 226.2 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 248.9 | 158.3 | 90.65 | 53.94 | 150.1 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.194 | 1.408 | 0.7864 | 0.4601 | 1.307 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 335.6 | 284.2 | 51.45 | 30.17 | 77.75 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 166 | 116.1 | 49.88 | 35 | 66.52 | 60 | 40 | 44 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.463 | 1.033 | 0.4304 | 0.2986 | 0.5796 | 60 | 40 | 44 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 0.6842 | 0.8421 | -0.1579 | -0.3158 | 0 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 1256 | 902 | 353.8 | 137.3 | 787.2 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 144.8 | 78.69 | 66.16 | 37.81 | 118.3 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 1.509 | 0.8683 | 0.6406 | 0.3566 | 1.172 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 859.2 | 759.6 | 99.63 | 69.31 | 140.5 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 99.11 | 66.26 | 32.84 | 18.79 | 49.69 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 1.032 | 0.7312 | 0.3012 | 0.1758 | 0.4487 | 19 | 13 | 16 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | 0.6098 | 0.6829 | -0.07317 | -0.2195 | 0.07317 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | 1215 | 994.5 | 220.4 | -16.97 | 531.8 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | 166.1 | 101.8 | 64.3 | 33.39 | 110.2 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | 1.681 | 1.085 | 0.5958 | 0.2834 | 1.051 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | 740.8 | 679.1 | 61.63 | 51.44 | 72.32 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | 101.3 | 69.54 | 31.76 | 21.97 | 42.12 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | 1.025 | 0.7408 | 0.2839 | 0.199 | 0.3742 | 41 | 25 | 28 | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 0.6333 | 0.7333 | -0.1 | -0.2167 | 0 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 1229 | 960.8 | 268 | 99.19 | 494.5 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 158.8 | 93.41 | 65.43 | 42.19 | 98.2 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 1.622 | 1.006 | 0.6158 | 0.3895 | 0.9372 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 778.3 | 704.6 | 73.67 | 60.15 | 89.4 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 100.6 | 68.5 | 32.1 | 24.03 | 41.03 | 60 | 38 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 1.027 | 0.7378 | 0.2894 | 0.2189 | 0.3675 | 60 | 38 | 44 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.5789 | 0.8947 | -0.3158 | -0.5263 | -0.1053 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 7649 | 2970 | 4680 | 1560 | 1.109e+04 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 7221 | 2722 | 4498 | 1462 | 1.071e+04 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 67.81 | 25.07 | 42.74 | 12.48 | 103.7 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 4429 | 2657 | 1771 | 7.716 | 4020 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 4180 | 2436 | 1745 | -10.76 | 4000 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 39.26 | 22.43 | 16.83 | -1.447 | 40.05 | 19 | 11 | 17 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7561 | 0.7805 | -0.02439 | -0.07317 | 0 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3250 | 2381 | 868.7 | 279.8 | 1560 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3081 | 2205 | 876.4 | 289 | 1565 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 27.64 | 19.64 | 7.995 | 2.382 | 14.59 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2457 | 1858 | 598.7 | 179.1 | 1081 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2330 | 1721 | 608.9 | 188.9 | 1092 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 20.9 | 15.33 | 5.566 | 1.545 | 10.18 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7 | 0.8167 | -0.1167 | -0.2 | -0.05 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 4402 | 2585 | 1817 | 855.8 | 3202 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 4165 | 2384 | 1781 | 835.9 | 3141 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 38.16 | 21.53 | 16.63 | 7.344 | 30.1 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 3081 | 2111 | 970.1 | 334 | 1746 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2916 | 1947 | 968.5 | 331.1 | 1745 | 60 | 42 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 26.71 | 17.58 | 9.132 | 2.654 | 16.98 | 60 | 42 | 49 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0 | 0.6842 | -0.6842 | -0.8947 | -0.4737 | 19 | 0 | 13 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | nan | 736.4 | nan | nan | nan | 19 | 0 | 13 | 2000 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | nan | 367.9 | nan | nan | nan | 19 | 0 | 13 | 2000 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | nan | 4.229 | nan | nan | nan | 19 | 0 | 13 | 2000 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.122 | 0.6585 | -0.5366 | -0.6829 | -0.3902 | 41 | 5 | 27 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1933 | 391.3 | 1542 | 647 | 4704 | 41 | 5 | 27 | 13 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 771.8 | 191.7 | 580.1 | 216.1 | 1996 | 41 | 5 | 27 | 13 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 13.54 | 2.754 | 10.79 | 4.605 | 33.02 | 41 | 5 | 27 | 13 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.08333 | 0.6667 | -0.5833 | -0.7 | -0.45 | 60 | 5 | 40 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 3410 | 503.5 | 2907 | 1208 | 1.614e+04 | 60 | 5 | 40 | 11 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 1393 | 248.9 | 1144 | 446.2 | 6437 | 60 | 5 | 40 | 11 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 21.97 | 3.233 | 18.74 | 8.084 | 102.5 | 60 | 5 | 40 | 11 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.2105 | 0.6842 | -0.4737 | -0.6842 | -0.2632 | 19 | 4 | 13 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 3157 | 736.4 | 2420 | 961.6 | 1.233e+04 | 19 | 4 | 13 | 25 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 1238 | 367.9 | 869.8 | 299 | 4796 | 19 | 4 | 13 | 25 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 15.81 | 4.229 | 11.58 | 4.395 | 60.36 | 19 | 4 | 13 | 25 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.4146 | 0.6585 | -0.2439 | -0.4146 | -0.07317 | 41 | 17 | 27 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 1267 | 391.3 | 875.3 | 552.6 | 1556 | 41 | 17 | 27 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 466.4 | 191.7 | 274.7 | 154.7 | 528.6 | 41 | 17 | 27 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 7.486 | 2.754 | 4.732 | 2.686 | 9.157 | 41 | 17 | 27 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.35 | 0.6667 | -0.3167 | -0.45 | -0.1833 | 60 | 21 | 40 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 1627 | 503.5 | 1123 | 709.9 | 1970 | 60 | 21 | 40 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 613.3 | 248.9 | 364.4 | 207.6 | 691.4 | 60 | 21 | 40 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 9.071 | 3.233 | 5.838 | 3.419 | 10.75 | 60 | 21 | 40 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0 | 0.2105 | -0.2105 | -0.4211 | -0.05263 | 19 | 0 | 4 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 1283 | nan | nan | nan | 19 | 0 | 4 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 434.8 | nan | nan | nan | 19 | 0 | 4 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | 8.618 | nan | nan | nan | 19 | 0 | 4 | 2000 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1951 | 0.4634 | -0.2683 | -0.4146 | -0.1463 | 41 | 8 | 19 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1524 | -1524 | -3904 | -504 | 41 | 8 | 19 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1089 | -1089 | -3471 | -169.1 | 41 | 8 | 19 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.958 | 13.76 | -9.8 | -33.57 | 1.208 | 41 | 8 | 19 | 1 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1333 | 0.3833 | -0.25 | -0.3667 | -0.15 | 60 | 8 | 23 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1482 | -1482 | -3534 | -596.7 | 60 | 8 | 23 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 975.3 | -975.3 | -2885 | -199.6 | 60 | 8 | 23 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 5.659 | 12.86 | -7.204 | -26.12 | 4.2 | 60 | 8 | 23 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.05263 | 0.6842 | -0.6316 | -0.8421 | -0.4211 | 19 | 1 | 13 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 1.443e+04 | 1256 | 1.318e+04 | 2447 | 1.377e+04 | 19 | 1 | 13 | 713 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 1259 | 144.8 | 1114 | 182.6 | 1319 | 19 | 1 | 13 | 713 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 28.49 | 2.499 | 25.99 | 5.215 | 28.74 | 19 | 1 | 13 | 713 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.122 | 0.6098 | -0.4878 | -0.6585 | -0.3171 | 41 | 5 | 25 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 5569 | 1215 | 4354 | 1739 | 1.297e+04 | 41 | 5 | 25 | 16 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 570.2 | 166.1 | 404.1 | 133.3 | 1490 | 41 | 5 | 25 | 16 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 12.63 | 2.76 | 9.87 | 4.12 | 30.68 | 41 | 5 | 25 | 16 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1 | 0.6333 | -0.5333 | -0.6667 | -0.4 | 60 | 6 | 38 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 7046 | 1229 | 5817 | 2604 | 2.007e+04 | 60 | 6 | 38 | 3 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 685 | 158.8 | 526.2 | 208.1 | 2020 | 60 | 6 | 38 | 3 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 15.27 | 2.671 | 12.6 | 5.788 | 43.64 | 60 | 6 | 38 | 3 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.5789 | 0.6842 | -0.1053 | -0.2632 | 0 | 19 | 11 | 13 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 2749 | 1256 | 1493 | 925 | 2786 | 19 | 11 | 13 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 273.6 | 144.8 | 128.8 | 67.28 | 270.8 | 19 | 11 | 13 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 4.759 | 2.499 | 2.26 | 1.287 | 4.496 | 19 | 11 | 13 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.6585 | 0.6098 | 0.04878 | -0.07317 | 0.1707 | 41 | 27 | 25 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 2325 | 1215 | 1111 | 765.7 | 1599 | 41 | 27 | 25 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 256.8 | 166.1 | 90.66 | 50.6 | 146.7 | 41 | 27 | 25 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 4.482 | 2.76 | 1.722 | 0.9712 | 2.81 | 41 | 27 | 25 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.6333 | 0.6333 | 0 | -0.1 | 0.1 | 60 | 38 | 38 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 2448 | 1229 | 1219 | 910.6 | 1655 | 60 | 38 | 38 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 261.7 | 158.8 | 102.8 | 67.29 | 153.4 | 60 | 38 | 38 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 4.562 | 2.671 | 1.892 | 1.249 | 2.818 | 60 | 38 | 38 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0 | 0.6316 | -0.6316 | -0.8421 | -0.4211 | 19 | 0 | 12 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 1321 | nan | nan | nan | 19 | 0 | 12 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 145.2 | nan | nan | nan | 19 | 0 | 12 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 3.21 | nan | nan | nan | 19 | 0 | 12 | 2000 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1951 | 0.7073 | -0.5122 | -0.6585 | -0.3659 | 41 | 8 | 29 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1227 | -1227 | -1562 | -1025 | 41 | 8 | 29 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 144.9 | -144.9 | -202 | -109.6 | 41 | 8 | 29 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.958 | 3.495 | 0.4623 | -1.193 | 5.251 | 41 | 8 | 29 | 1 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1333 | 0.6833 | -0.55 | -0.6667 | -0.4167 | 60 | 8 | 41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1254 | -1254 | -1545 | -1072 | 60 | 8 | 41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 145 | -145 | -190.4 | -114 | 60 | 8 | 41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 5.659 | 3.412 | 2.248 | 0.04329 | 10.57 | 60 | 8 | 41 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.05263 | 0.5789 | -0.5263 | -0.7895 | -0.2632 | 19 | 1 | 11 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 5.049e+04 | 7649 | 4.284e+04 | -2108 | 6.669e+04 | 19 | 1 | 11 | 713 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 4.628e+04 | 7221 | 3.906e+04 | -2693 | 6.263e+04 | 19 | 1 | 11 | 713 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 440.4 | 68.93 | 371.4 | -30.19 | 611.9 | 19 | 1 | 11 | 713 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1463 | 0.7561 | -0.6098 | -0.7561 | -0.4634 | 41 | 6 | 31 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 1.27e+04 | 3250 | 9449 | 3512 | 3.522e+04 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.176e+04 | 3081 | 8677 | 3148 | 3.26e+04 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 110 | 28.59 | 81.43 | 30.08 | 305.9 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1167 | 0.7 | -0.5833 | -0.7167 | -0.45 | 60 | 7 | 42 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.81e+04 | 4402 | 1.369e+04 | 4907 | 4.926e+04 | 60 | 7 | 42 | 2 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.669e+04 | 4165 | 1.252e+04 | 4263 | 4.585e+04 | 60 | 7 | 42 | 2 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 157.2 | 39.16 | 118.1 | 39.48 | 437 | 60 | 7 | 42 | 2 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.6842 | 0.5789 | 0.1053 | -0.1579 | 0.3158 | 19 | 13 | 11 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 8622 | 7649 | 972.6 | -5578 | 5902 | 19 | 13 | 11 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 8044 | 7221 | 822.7 | -5551 | 5514 | 19 | 13 | 11 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 75.16 | 68.93 | 6.228 | -57.34 | 53.08 | 19 | 13 | 11 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.561 | 0.7561 | -0.1951 | -0.3171 | -0.07317 | 41 | 23 | 31 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 7311 | 3250 | 4061 | 2555 | 6684 | 41 | 23 | 31 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 6731 | 3081 | 3650 | 2245 | 6090 | 41 | 23 | 31 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 62.11 | 28.59 | 33.52 | 20.46 | 56.32 | 41 | 23 | 31 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.6 | 0.7 | -0.1 | -0.2167 | 0.01667 | 60 | 36 | 42 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 7784 | 4402 | 3382 | 1655 | 5530 | 60 | 36 | 42 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 7205 | 4165 | 3040 | 1367 | 5091 | 60 | 36 | 42 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 66.82 | 39.16 | 27.67 | 11.37 | 47.44 | 60 | 36 | 42 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0 | 0.3684 | -0.3684 | -0.5789 | -0.1579 | 19 | 0 | 7 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 8551 | nan | nan | nan | 19 | 0 | 7 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 8077 | nan | nan | nan | 19 | 0 | 7 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | 75.6 | nan | nan | nan | 19 | 0 | 7 | 2000 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1951 | 0.6829 | -0.4878 | -0.6341 | -0.3415 | 41 | 8 | 28 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4098 | -4098 | -5539 | -3145 | 41 | 8 | 28 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3809 | -3809 | -5171 | -2888 | 41 | 8 | 28 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.958 | 36.43 | -32.47 | -44.21 | -23.71 | 41 | 8 | 28 | 1 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1333 | 0.5833 | -0.45 | -0.5833 | -0.3333 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4989 | -4989 | -6579 | -3899 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4663 | -4663 | -6180 | -3620 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 5.659 | 44.26 | -38.6 | -51.02 | -28.17 | 60 | 8 | 35 | 0 |

## RQ3: thinking and few-shot against baseline

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.6842 | 0.6842 | 0 | -0.2632 | 0.2632 | 19 | 13 | 13 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1256 | 736.4 | 519.4 | 71.99 | 1047 | 19 | 13 | 13 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 144.8 | 367.9 | -223.1 | -458 | -104.6 | 19 | 13 | 13 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 2.499 | 4.229 | -1.73 | -4.06 | -0.2988 | 19 | 13 | 13 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.6098 | 0.6585 | -0.04878 | -0.1707 | 0.07317 | 41 | 25 | 27 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 1215 | 391.3 | 823.5 | 627.5 | 1150 | 41 | 25 | 27 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 166.1 | 191.7 | -25.55 | -69.24 | 13.43 | 41 | 25 | 27 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 2.76 | 2.754 | 0.005873 | -0.563 | 0.5846 | 41 | 25 | 27 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.6333 | 0.6667 | -0.03333 | -0.1333 | 0.08333 | 60 | 38 | 40 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 1229 | 503.5 | 725.4 | 545.7 | 972.2 | 60 | 38 | 40 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 158.8 | 248.9 | -90.11 | -157.3 | -42.12 | 60 | 38 | 40 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 2.671 | 3.233 | -0.5628 | -1.32 | 0.0007648 | 60 | 38 | 40 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.5789 | 0.6842 | -0.1053 | -0.3684 | 0.1579 | 19 | 11 | 13 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 7649 | 736.4 | 6913 | 3657 | 1.35e+04 | 19 | 11 | 13 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 7221 | 367.9 | 6853 | 3613 | 1.332e+04 | 19 | 11 | 13 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 68.93 | 4.229 | 64.7 | 33 | 128.4 | 19 | 11 | 13 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7561 | 0.6585 | 0.09756 | 0.02439 | 0.1951 | 41 | 31 | 27 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3250 | 391.3 | 2858 | 2026 | 3959 | 41 | 31 | 27 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3081 | 191.7 | 2889 | 2049 | 4004 | 41 | 31 | 27 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 28.59 | 2.754 | 25.84 | 18.07 | 36.17 | 41 | 31 | 27 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7 | 0.6667 | 0.03333 | -0.06667 | 0.1333 | 60 | 42 | 40 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 4402 | 503.5 | 3898 | 2755 | 5382 | 60 | 42 | 40 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 4165 | 248.9 | 3916 | 2778 | 5397 | 60 | 42 | 40 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 39.16 | 3.233 | 35.92 | 24.95 | 50.32 | 60 | 42 | 40 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1 | 0 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 1.443e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 1259 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 28.49 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.122 | 0.122 | 0 | -0.07317 | 0.07317 | 41 | 5 | 5 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 5569 | 1933 | 3636 | 1415 | 1.179e+04 | 41 | 5 | 5 | 21 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 570.2 | 771.8 | -201.6 | -1154 | 447.4 | 41 | 5 | 5 | 21 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 12.63 | 13.54 | -0.9137 | -17.13 | 14.46 | 41 | 5 | 5 | 21 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.1 | 0.08333 | 0.01667 | -0.03333 | 0.08333 | 60 | 6 | 5 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 7046 | 3410 | 3636 | -2040 | 1.542e+04 | 60 | 6 | 5 | 13 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 685 | 1393 | -708 | -4539 | 14.54 | 60 | 6 | 5 | 13 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 15.27 | 21.97 | -6.701 | -60.9 | 8.82 | 60 | 6 | 5 | 13 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1 | 0 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 5.049e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 4.628e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 440.4 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.1463 | 0.122 | 0.02439 | -0.04878 | 0.122 | 41 | 6 | 5 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 1.27e+04 | 1933 | 1.077e+04 | 5196 | 3.365e+04 | 41 | 6 | 5 | 14 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 1.176e+04 | 771.8 | 1.099e+04 | 5568 | 3.368e+04 | 41 | 6 | 5 | 14 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 110 | 13.54 | 96.48 | 46.87 | 299 | 41 | 6 | 5 | 14 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.1167 | 0.08333 | 0.03333 | -0.03333 | 0.1 | 60 | 7 | 5 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 1.81e+04 | 3410 | 1.469e+04 | 6475 | 4.338e+04 | 60 | 7 | 5 | 12 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 1.669e+04 | 1393 | 1.53e+04 | 7548 | 4.554e+04 | 60 | 7 | 5 | 12 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 157.2 | 21.97 | 135.2 | 62.34 | 398.3 | 60 | 7 | 5 | 12 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.5789 | 0.2105 | 0.3684 | 0.05263 | 0.6842 | 19 | 11 | 4 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 2749 | 3157 | -407.8 | -1.042e+04 | 1935 | 19 | 11 | 4 | 25 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 273.6 | 1238 | -964.1 | -4988 | -322.5 | 19 | 11 | 4 | 25 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 4.759 | 15.81 | -11.05 | -60.63 | -2.795 | 19 | 11 | 4 | 25 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.6585 | 0.4146 | 0.2439 | 0.07317 | 0.4146 | 41 | 27 | 17 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 2325 | 1267 | 1059 | 383.1 | 1645 | 41 | 27 | 17 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 256.8 | 466.4 | -209.6 | -451.8 | -88.36 | 41 | 27 | 17 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 4.482 | 7.486 | -3.004 | -7.054 | -0.9221 | 41 | 27 | 17 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.6333 | 0.35 | 0.2833 | 0.1333 | 0.4333 | 60 | 38 | 21 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 2448 | 1627 | 821.4 | -31.08 | 1477 | 60 | 38 | 21 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 261.7 | 613.3 | -351.7 | -703.5 | -185.7 | 60 | 38 | 21 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 4.562 | 9.071 | -4.509 | -9.718 | -1.986 | 60 | 38 | 21 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.6842 | 0.2105 | 0.4737 | 0.2632 | 0.6842 | 19 | 13 | 4 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 8622 | 3157 | 5465 | -4081 | 1.063e+04 | 19 | 13 | 4 | 25 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 8044 | 1238 | 6806 | 2593 | 1.206e+04 | 19 | 13 | 4 | 25 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 75.16 | 15.81 | 59.35 | 10.87 | 108.8 | 19 | 13 | 4 | 25 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.561 | 0.4146 | 0.1463 | 0 | 0.2927 | 41 | 23 | 17 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 7311 | 1267 | 6044 | 4167 | 9053 | 41 | 23 | 17 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 6731 | 466.4 | 6265 | 4438 | 9208 | 41 | 23 | 17 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 62.11 | 7.486 | 54.63 | 37.85 | 81.84 | 41 | 23 | 17 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.6 | 0.35 | 0.25 | 0.1167 | 0.3833 | 60 | 36 | 21 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 7784 | 1627 | 6158 | 4367 | 8584 | 60 | 36 | 21 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 7205 | 613.3 | 6592 | 4860 | 9088 | 60 | 36 | 21 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 66.82 | 9.071 | 57.75 | 41.54 | 80.61 | 60 | 36 | 21 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.6316 | 0.2105 | 0.4211 | 0.1579 | 0.6842 | 19 | 12 | 4 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1321 | 1283 | 37.75 | -3961 | 952.2 | 19 | 12 | 4 | 20 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 145.2 | 434.8 | -289.6 | -1654 | -59.13 | 19 | 12 | 4 | 20 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.21 | 8.618 | -5.408 | -31.34 | -0.9371 | 19 | 12 | 4 | 20 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7073 | 0.4634 | 0.2439 | 0.09756 | 0.3902 | 41 | 29 | 19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1227 | 1524 | -296.6 | -2643 | 721.6 | 41 | 29 | 19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 144.9 | 1089 | -944.2 | -3304 | -44.62 | 41 | 29 | 19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.495 | 13.76 | -10.26 | -34.1 | -0.6561 | 41 | 29 | 19 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.6833 | 0.3833 | 0.3 | 0.1667 | 0.4333 | 60 | 41 | 23 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1254 | 1482 | -227.3 | -2168 | 667.5 | 60 | 41 | 23 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 145 | 975.3 | -830.3 | -2723 | -70.44 | 60 | 41 | 23 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.412 | 12.86 | -9.452 | -29.32 | -1.173 | 60 | 41 | 23 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.3684 | 0.2105 | 0.1579 | -0.1053 | 0.4211 | 19 | 7 | 4 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 8551 | 1283 | 7267 | 2118 | 1.759e+04 | 19 | 7 | 4 | 20 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 8077 | 434.8 | 7642 | 4084 | 1.749e+04 | 19 | 7 | 4 | 20 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 75.6 | 8.618 | 66.98 | 26.75 | 158.3 | 19 | 7 | 4 | 20 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6829 | 0.4634 | 0.2195 | 0.07317 | 0.3659 | 41 | 28 | 19 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4098 | 1524 | 2575 | 280.2 | 4297 | 41 | 28 | 19 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3809 | 1089 | 2720 | 512.1 | 4461 | 41 | 28 | 19 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 36.43 | 13.76 | 22.67 | -0.5531 | 39.08 | 41 | 28 | 19 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.5833 | 0.3833 | 0.2 | 0.08333 | 0.3333 | 60 | 35 | 23 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4989 | 1482 | 3507 | 1531 | 5227 | 60 | 35 | 23 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 4663 | 975.3 | 3688 | 1816 | 5405 | 60 | 35 | 23 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 44.26 | 12.86 | 31.4 | 11.97 | 47.61 | 60 | 35 | 23 | 0 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0.1333 |  | 0 |  |  | 60 | 8 |  |  |

## A_oracle determinism across runs

Annotated code, py2many output and outcome should not vary.

| field | tasks compared (two or more runs) | tasks that differ | differing tasks |
|---|---|---|---|
| annotated code | 0 | 0 |  |
| py2many output | 0 | 0 |  |
| outcome | 0 | 0 |  |

## Simulated lower generation caps

Calls longer than the cap are cut there and fail; cost is recharged at the call's own decode rate.

| cap | configuration | condition | pass@1 | solved per run | tokens per correct (total) | tokens per correct (generated) | seconds per correct | truncation rate |
|---|---|---|---|---|---|---|---|---|
| 2048 | baseline | C0 | 0.6667 | 40 | 503.5 | 248.9 | 3.233 | 0 |
| 2048 | baseline | A | 0.08333 | 5 | 3410 | 1393 | 21.97 | 0 |
| 2048 | baseline | B | 0.35 | 21 | 1627 | 613.3 | 9.071 | 0 |
| 2048 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 2048 | baseline | B_oracle | 0.3833 | 23 | 858.5 | 352 | 6.479 | 0.01667 |
| 2048 | few-shot | C0 | 0.6333 | 38 | 1229 | 158.8 | 2.671 | 0 |
| 2048 | few-shot | A | 0.1 | 6 | 7046 | 685 | 15.27 | 0 |
| 2048 | few-shot | B | 0.6333 | 38 | 2448 | 261.7 | 4.562 | 0 |
| 2048 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 2048 | few-shot | B_oracle | 0.6833 | 41 | 1254 | 145 | 3.412 | 0 |
| 2048 | thinking | C0 | 0.4 | 24 | 4554 | 4140 | 37.92 | 0.4833 |
| 2048 | thinking | A | 0.1 | 6 | 1.523e+04 | 1.359e+04 | 125.9 | 0.2833 |
| 2048 | thinking | B | 0.3167 | 19 | 8719 | 7824 | 71.06 | 0.3107 |
| 2048 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 2048 | thinking | B_oracle | 0.2333 | 14 | 7743 | 6928 | 65.22 | 0.55 |
| 4096 | baseline | C0 | 0.6667 | 40 | 503.5 | 248.9 | 3.233 | 0 |
| 4096 | baseline | A | 0.08333 | 5 | 3410 | 1393 | 21.97 | 0 |
| 4096 | baseline | B | 0.35 | 21 | 1627 | 613.3 | 9.071 | 0 |
| 4096 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 4096 | baseline | B_oracle | 0.3833 | 23 | 947.5 | 441 | 7.391 | 0.01667 |
| 4096 | few-shot | C0 | 0.6333 | 38 | 1229 | 158.8 | 2.671 | 0 |
| 4096 | few-shot | A | 0.1 | 6 | 7046 | 685 | 15.27 | 0 |
| 4096 | few-shot | B | 0.6333 | 38 | 2448 | 261.7 | 4.562 | 0 |
| 4096 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 4096 | few-shot | B_oracle | 0.6833 | 41 | 1254 | 145 | 3.412 | 0 |
| 4096 | thinking | C0 | 0.6 | 36 | 4060 | 3784 | 35.03 | 0.2 |
| 4096 | thinking | A | 0.1167 | 7 | 1.605e+04 | 1.464e+04 | 136.6 | 0.05 |
| 4096 | thinking | B | 0.55 | 33 | 7340 | 6730 | 62 | 0.06838 |
| 4096 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 4096 | thinking | B_oracle | 0.4333 | 26 | 5941 | 5502 | 51.84 | 0.2333 |
| 8192 | baseline | C0 | 0.6667 | 40 | 503.5 | 248.9 | 3.233 | 0 |
| 8192 | baseline | A | 0.08333 | 5 | 3410 | 1393 | 21.97 | 0 |
| 8192 | baseline | B | 0.35 | 21 | 1627 | 613.3 | 9.071 | 0 |
| 8192 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 8192 | baseline | B_oracle | 0.3833 | 23 | 1126 | 619.1 | 9.215 | 0.01667 |
| 8192 | few-shot | C0 | 0.6333 | 38 | 1229 | 158.8 | 2.671 | 0 |
| 8192 | few-shot | A | 0.1 | 6 | 7046 | 685 | 15.27 | 0 |
| 8192 | few-shot | B | 0.6333 | 38 | 2448 | 261.7 | 4.562 | 0 |
| 8192 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 8192 | few-shot | B_oracle | 0.6833 | 41 | 1254 | 145 | 3.412 | 0 |
| 8192 | thinking | C0 | 0.65 | 39 | 4415 | 4160 | 38.84 | 0.06667 |
| 8192 | thinking | A | 0.1167 | 7 | 1.725e+04 | 1.585e+04 | 148.6 | 0.01667 |
| 8192 | thinking | B | 0.6 | 36 | 7519 | 6945 | 64.27 | 0.01681 |
| 8192 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.659 | 0 |
| 8192 | thinking | B_oracle | 0.5833 | 35 | 4989 | 4663 | 44.26 | 0 |
