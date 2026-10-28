# Analysis summary

Run directories: runs/pilot-01. Runs: 1. 60 tasks, 900 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 19 | 14 | 0.7368 | 0.7368 | 0.7368 to 0.7368 | 684.3 | 684.3 | 684.3 to 684.3 | 342.1 | 342.1 | 342.1 to 342.1 | 3.954 | 3.954 | 3.954 to 3.954 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | C0 | mbpp | 41 | 29 | 0.7073 | 0.7073 | 0.7073 to 0.7073 | 362.3 | 362.3 | 362.3 to 362.3 | 176.4 | 176.4 | 176.4 to 176.4 | 2.57 | 2.57 | 2.57 to 2.57 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | C0 | combined | 60 | 43 | 0.7167 | 0.7167 | 0.7167 to 0.7167 | 467.1 | 467.1 | 467.1 to 467.1 | 230.4 | 230.4 | 230.4 to 230.4 | 3.021 | 3.021 | 3.021 to 3.021 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | A | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  |  | - |  | 0 | 0 | 0 to 0 |
| baseline | A | mbpp | 41 | 6 | 0.1463 | 0.1463 | 0.1463 to 0.1463 | 1610 | 1610 | 1610 to 1610 | 642.2 | 642.2 | 642.2 to 642.2 | 11.32 | 11.32 | 11.32 to 11.32 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | A | combined | 60 | 6 | 0.1 | 0.1 | 0.1 to 0.1 | 2842 | 2842 | 2842 to 2842 | 1161 | 1161 | 1161 to 1161 | 18.27 | 18.27 | 18.27 to 18.27 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | B | humaneval | 19 | 4 | 0.2105 | 0.2105 | 0.2105 to 0.2105 | 3193 | 3193 | 3193 to 3193 | 1272 | 1272 | 1272 to 1272 | 16.06 | 16.06 | 16.06 to 16.06 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | B | mbpp | 41 | 17 | 0.4146 | 0.4146 | 0.4146 to 0.4146 | 1273 | 1273 | 1273 to 1273 | 470.8 | 470.8 | 470.8 to 470.8 | 7.522 | 7.522 | 7.522 to 7.522 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | B | combined | 60 | 21 | 0.35 | 0.35 | 0.35 to 0.35 | 1638 | 1638 | 1638 to 1638 | 623.4 | 623.4 | 623.4 to 623.4 | 9.148 | 9.148 | 9.148 to 9.148 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.305 | 1.305 | 1.305 to 1.305 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.917 | 3.917 | 3.917 to 3.917 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.594 | 5.594 | 5.594 to 5.594 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 19 | 5 | 0.2632 | 0.2632 | 0.2632 to 0.2632 | 1020 | 1020 | 1020 to 1020 | 342.4 | 342.4 | 342.4 to 342.4 | 6.837 | 6.837 | 6.837 to 6.837 |  | - |  | 0 | 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 41 | 17 | 0.4146 | 0.4146 | 0.4146 to 0.4146 | 1698 | 1698 | 1698 to 1698 | 1212 | 1212 | 1212 to 1212 | 15.3 | 15.3 | 15.3 to 15.3 |  | - |  | 0.02439 | 0.02439 | 0.02439 to 0.02439 |
| baseline | B_oracle | combined | 60 | 22 | 0.3667 | 0.3667 | 0.3667 to 0.3667 | 1544 | 1544 | 1544 to 1544 | 1014 | 1014 | 1014 to 1014 | 13.38 | 13.38 | 13.38 to 13.38 |  | - |  | 0.01667 | 0.01667 | 0.01667 to 0.01667 |
| few-shot | C0 | humaneval | 19 | 1 | 0.05263 | 0.05263 | 0.05263 to 0.05263 | 1.562e+04 | 1.562e+04 | 1.562e+04 to 1.562e+04 | 1636 | 1636 | 1636 to 1636 | 27.43 | 27.43 | 27.43 to 27.43 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | C0 | mbpp | 41 | 7 | 0.1707 | 0.1707 | 0.1707 to 0.1707 | 4147 | 4147 | 4147 to 4147 | 541.6 | 541.6 | 541.6 to 541.6 | 8.67 | 8.67 | 8.67 to 8.67 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | C0 | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 5581 | 5581 | 5581 to 5581 | 678.4 | 678.4 | 678.4 to 678.4 | 11.02 | 11.02 | 11.02 to 11.02 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | A | humaneval | 19 | 1 | 0.05263 | 0.05263 | 0.05263 to 0.05263 | 1.446e+04 | 1.446e+04 | 1.446e+04 to 1.446e+04 | 1288 | 1288 | 1288 to 1288 | 28.35 | 28.35 | 28.35 to 28.35 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | A | mbpp | 41 | 5 | 0.122 | 0.122 | 0.122 to 0.122 | 5568 | 5568 | 5568 to 5568 | 568.8 | 568.8 | 568.8 to 568.8 | 12.63 | 12.63 | 12.63 to 12.63 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | A | combined | 60 | 6 | 0.1 | 0.1 | 0.1 to 0.1 | 7050 | 7050 | 7050 to 7050 | 688.7 | 688.7 | 688.7 to 688.7 | 15.25 | 15.25 | 15.25 to 15.25 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | B | humaneval | 19 | 2 | 0.1053 | 0.1053 | 0.1053 to 0.1053 | 1.486e+04 | 1.486e+04 | 1.486e+04 to 1.486e+04 | 1458 | 1458 | 1458 to 1458 | 24.51 | 24.51 | 24.51 to 24.51 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | B | mbpp | 41 | 5 | 0.122 | 0.122 | 0.122 to 0.122 | 1.229e+04 | 1.229e+04 | 1.229e+04 to 1.229e+04 | 1316 | 1316 | 1316 to 1316 | 21.55 | 21.55 | 21.55 to 21.55 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | B | combined | 60 | 7 | 0.1167 | 0.1167 | 0.1167 to 0.1167 | 1.302e+04 | 1.302e+04 | 1.302e+04 to 1.302e+04 | 1357 | 1357 | 1357 to 1357 | 22.39 | 22.39 | 22.39 to 22.39 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.305 | 1.305 | 1.305 to 1.305 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.917 | 3.917 | 3.917 to 3.917 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.594 | 5.594 | 5.594 to 5.594 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 19 | 2 | 0.1053 | 0.1053 | 0.1053 to 0.1053 | 7655 | 7655 | 7655 to 7655 | 830.5 | 830.5 | 830.5 to 830.5 | 17.74 | 17.74 | 17.74 to 17.74 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 41 | 10 | 0.2439 | 0.2439 | 0.2439 to 0.2439 | 3450 | 3450 | 3450 to 3450 | 410.1 | 410.1 | 410.1 to 410.1 | 8.125 | 8.125 | 8.125 to 8.125 |  | - |  | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | combined | 60 | 12 | 0.2 | 0.2 | 0.2 to 0.2 | 4150 | 4150 | 4150 to 4150 | 480.2 | 480.2 | 480.2 to 480.2 | 9.728 | 9.728 | 9.728 to 9.728 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | C0 | humaneval | 19 | 16 | 0.8421 | 0.8421 | 0.8421 to 0.8421 | 4778 | 4778 | 4778 to 4778 | 4484 | 4484 | 4484 to 4484 | 42.8 | 42.8 | 42.8 to 42.8 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | C0 | mbpp | 41 | 31 | 0.7561 | 0.7561 | 0.7561 to 0.7561 | 3113 | 3113 | 3113 to 3113 | 2944 | 2944 | 2944 to 2944 | 27.39 | 27.39 | 27.39 to 27.39 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | C0 | combined | 60 | 47 | 0.7833 | 0.7833 | 0.7833 to 0.7833 | 3680 | 3680 | 3680 to 3680 | 3468 | 3468 | 3468 to 3468 | 32.63 | 32.63 | 32.63 to 32.63 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | A | humaneval | 19 | 1 | 0.05263 | 0.05263 | 0.05263 to 0.05263 | 4.441e+04 | 4.441e+04 | 4.441e+04 to 4.441e+04 | 4.021e+04 | 4.021e+04 | 4.021e+04 to 4.021e+04 | 374.9 | 374.9 | 374.9 to 374.9 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | A | mbpp | 41 | 6 | 0.1463 | 0.1463 | 0.1463 to 0.1463 | 1.139e+04 | 1.139e+04 | 1.139e+04 to 1.139e+04 | 1.045e+04 | 1.045e+04 | 1.045e+04 to 1.045e+04 | 97.17 | 97.17 | 97.17 to 97.17 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | A | combined | 60 | 7 | 0.1167 | 0.1167 | 0.1167 to 0.1167 | 1.611e+04 | 1.611e+04 | 1.611e+04 to 1.611e+04 | 1.47e+04 | 1.47e+04 | 1.47e+04 to 1.47e+04 | 136.8 | 136.8 | 136.8 to 136.8 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | B | humaneval | 19 | 10 | 0.5263 | 0.5263 | 0.5263 to 0.5263 | 9121 | 9121 | 9121 to 9121 | 8372 | 8372 | 8372 to 8372 | 77.24 | 77.24 | 77.24 to 77.24 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | B | mbpp | 41 | 25 | 0.6098 | 0.6098 | 0.6098 to 0.6098 | 6914 | 6914 | 6914 to 6914 | 6379 | 6379 | 6379 to 6379 | 58.54 | 58.54 | 58.54 to 58.54 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | B | combined | 60 | 35 | 0.5833 | 0.5833 | 0.5833 to 0.5833 | 7545 | 7545 | 7545 to 7545 | 6948 | 6948 | 6948 to 6948 | 63.89 | 63.89 | 63.89 to 63.89 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | A_oracle | humaneval | 19 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.305 | 1.305 | 1.305 to 1.305 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 41 | 8 | 0.1951 | 0.1951 | 0.1951 to 0.1951 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 3.917 | 3.917 | 3.917 to 3.917 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | combined | 60 | 8 | 0.1333 | 0.1333 | 0.1333 to 0.1333 | 0 | 0 | 0 to 0 | 0 | 0 | 0 to 0 | 5.594 | 5.594 | 5.594 to 5.594 | 1.307 | 1.307 | 1.307 to 1.307 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 19 | 9 | 0.4737 | 0.4737 | 0.4737 to 0.4737 | 6628 | 6628 | 6628 to 6628 | 6260 | 6260 | 6260 to 6260 | 58.78 | 58.78 | 58.78 to 58.78 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 41 | 26 | 0.6341 | 0.6341 | 0.6341 to 0.6341 | 4601 | 4601 | 4601 to 4601 | 4289 | 4289 | 4289 to 4289 | 41.17 | 41.17 | 41.17 to 41.17 |  | - |  | 0 | 0 | 0 to 0 |
| thinking | B_oracle | combined | 60 | 35 | 0.5833 | 0.5833 | 0.5833 to 0.5833 | 5122 | 5122 | 5122 to 5122 | 4796 | 4796 | 4796 to 4796 | 45.7 | 45.7 | 45.7 to 45.7 |  | - |  | 0 | 0 | 0 to 0 |

## Tokens by kind

Totals, and the median over tasks of a task's mean over its runs.

| configuration | condition | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|
| baseline | C0 | 10181 | 0 | 9906 | 137 | 0 | 125 |
| baseline | A | 10087 | 0 | 6966 | 145 | 0 | 94 |
| baseline | B | 21316 | 0 | 13092 | 335.5 | 0 | 193 |
| baseline | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| baseline | B_oracle | 11644 | 0 | 22316 | 180.5 | 0 | 84.5 |
| few-shot | C0 | 39221 | 0 | 5427 | 621 | 0 | 76 |
| few-shot | A | 38167 | 0 | 4132 | 613 | 0 | 59.5 |
| few-shot | B | 81669 | 0 | 9496 | 1344 | 0 | 132.5 |
| few-shot | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| few-shot | B_oracle | 44044 | 0 | 5762 | 720.5 | 0 | 82.5 |
| thinking | C0 | 9941 | 153881 | 9127 | 133 | 1718 | 122 |
| thinking | A | 9847 | 96826 | 6095 | 141 | 1248 | 87.5 |
| thinking | B | 20871 | 230756 | 12436 | 334.5 | 3308 | 182 |
| thinking | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| thinking | B_oracle | 11404 | 161255 | 6612 | 176.5 | 2118 | 89.5 |

## Tokens by stage (per call)

Each condition's tokens split into its LLM calls, as totals and per-task medians.

| configuration | condition | call | calls | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | C0 | 60 | 10181 | 0 | 9906 | 137 | 0 | 125 |
| baseline | A | S1 | 60 | 10087 | 0 | 6966 | 145 | 0 | 94 |
| baseline | B | S1 | 60 | 10087 | 0 | 6966 | 145 | 0 | 94 |
| baseline | B | B | 60 | 11229 | 0 | 6126 | 180.5 | 0 | 91 |
| baseline | B_oracle | BO | 60 | 11644 | 0 | 22316 | 180.5 | 0 | 84.5 |
| few-shot | C0 | C0 | 60 | 39221 | 0 | 5427 | 621 | 0 | 76 |
| few-shot | A | S1 | 60 | 38167 | 0 | 4132 | 613 | 0 | 59.5 |
| few-shot | B | S1 | 60 | 38167 | 0 | 4132 | 613 | 0 | 59.5 |
| few-shot | B | B | 60 | 43502 | 0 | 5364 | 719 | 0 | 75.5 |
| few-shot | B_oracle | BO | 60 | 44044 | 0 | 5762 | 720.5 | 0 | 82.5 |
| thinking | C0 | C0 | 60 | 9941 | 153881 | 9127 | 133 | 1718 | 122 |
| thinking | A | S1 | 60 | 9847 | 96826 | 6095 | 141 | 1248 | 87.5 |
| thinking | B | S1 | 60 | 9847 | 96826 | 6095 | 141 | 1248 | 87.5 |
| thinking | B | B | 60 | 11024 | 133930 | 6341 | 176 | 1980 | 89 |
| thinking | B_oracle | BO | 60 | 11404 | 161255 | 6612 | 176.5 | 2118 | 89.5 |

## Time by stage

Test seconds are measured but not charged; every other stage is charged.

| configuration | condition | prefill total s | decode total s | annotation total s | transpile total s | compile total s | test total s | prefill mean s per attempt | decode mean s per attempt | annotation mean s per attempt | transpile mean s per attempt | compile mean s per attempt | test mean s per attempt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 2.773 | 84.44 | 0 | 0 | 42.67 | 2.719 | 0.04622 | 1.407 | 0 | 0 | 0.7111 | 0.04532 |
| baseline | A | 2.771 | 59.1 | 24.01 | 7 | 16.76 | 0.469 | 0.04619 | 0.985 | 0.4002 | 0.1167 | 0.2793 | 0.007817 |
| baseline | B | 5.696 | 111.1 | 24.01 | 0 | 51.35 | 1.348 | 0.09493 | 1.851 | 0.4002 | 0 | 0.8559 | 0.02246 |
| baseline | A_oracle | 0 | 0 | 23.63 | 6.997 | 14.12 | 0.1555 | 0 | 0 | 0.3939 | 0.1166 | 0.2354 | 0.002592 |
| baseline | B_oracle | 3.014 | 218.2 | 23.63 | 0 | 49.43 | 0.6589 | 0.05023 | 3.637 | 0.3939 | 0 | 0.8238 | 0.01098 |
| few-shot | C0 | 9.237 | 46.67 | 0 | 0 | 32.21 | 10.4 | 0.1539 | 0.7779 | 0 | 0 | 0.5369 | 0.1733 |
| few-shot | A | 9.012 | 35.39 | 23.67 | 6.996 | 16.43 | 0.7065 | 0.1502 | 0.5898 | 0.3945 | 0.1166 | 0.2738 | 0.01177 |
| few-shot | B | 19.09 | 81.62 | 23.67 | 0 | 32.37 | 0.7202 | 0.3182 | 1.36 | 0.3945 | 0 | 0.5395 | 0.012 |
| few-shot | A_oracle | 0 | 0 | 23.63 | 6.997 | 14.12 | 0.1555 | 0 | 0 | 0.3939 | 0.1166 | 0.2354 | 0.002592 |
| few-shot | B_oracle | 10.2 | 49.87 | 23.63 | 0 | 33.02 | 0.4674 | 0.1701 | 0.8312 | 0.3939 | 0 | 0.5504 | 0.00779 |
| thinking | C0 | 2.71 | 1487 | 0 | 0 | 44.37 | 3.837 | 0.04517 | 24.78 | 0 | 0 | 0.7395 | 0.06395 |
| thinking | A | 2.701 | 909.5 | 23.41 | 6.999 | 15.22 | 0.4885 | 0.04502 | 15.16 | 0.3902 | 0.1166 | 0.2537 | 0.008142 |
| thinking | B | 5.607 | 2157 | 23.41 | 0 | 49.69 | 1.989 | 0.09345 | 35.96 | 0.3902 | 0 | 0.8282 | 0.03315 |
| thinking | A_oracle | 0 | 0 | 23.63 | 6.997 | 14.12 | 0.1555 | 0 | 0 | 0.3939 | 0.1166 | 0.2354 | 0.002592 |
| thinking | B_oracle | 2.987 | 1518 | 23.63 | 0 | 54.31 | 1.265 | 0.04978 | 25.31 | 0.3939 | 0 | 0.9052 | 0.02108 |

## Tasks never solved (any condition, configuration or run)

For hand inspection (§4.1). Known issues come from harness_validation.csv and reference_check.csv when they exist.

| task | source | attempts | failure steps | known issues |
|---|---|---|---|---|
| HumanEval_92_any_int | humaneval | 15 | compile_error, failed_test | asserts contradict each other, HumanEval-X solution rejected |
| mbpp_443_largest_neg | mbpp | 15 | compile_error, failed_test, transpiler_rejection | no |
| mbpp_640_remove_parenthesis | mbpp | 15 | compile_error, failed_test | no |
| mbpp_783_rgb_to_hsv | mbpp | 15 | compile_error, failed_test | reference fails its Python tests |

## Stage-1 pass rate

Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure.

| configuration | stage-1 attempts | Python ran | Python passed | pass rate | pass rate, per run | pass rate, range |
|---|---|---|---|---|---|---|
| baseline | 60 | 60 | 45 | 0.75 | 0.75 | 0.75 to 0.75 |
| few-shot | 60 | 60 | 44 | 0.7333 | 0.7333 | 0.7333 to 0.7333 |
| thinking | 60 | 60 | 49 | 0.8167 | 0.8167 | 0.8167 to 0.8167 |

## Support rate

Share of py2many runs that produced C++, for the reference and for stage-1 inputs.

| input | configuration | transpiles | ok | support rate | rejections by reason |
|---|---|---|---|---|---|
| S1 | baseline | 60 | 44 | 0.7333 | failed: 16 |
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
| A | baseline | 35 | 0 | 35 | 0 |
| A | few-shot | 28 | 0 | 28 | 0 |
| A | thinking | 25 | 0 | 25 | 0 |
| A_oracle | - | 32 | 0 | 32 | 0 |
| B | baseline | 31 | 0 | 0 | 31 |
| B | few-shot | 48 | 0 | 0 | 48 |
| B | thinking | 14 | 0 | 0 | 14 |
| B_oracle | baseline | 35 | 0 | 0 | 35 |
| B_oracle | few-shot | 46 | 0 | 0 | 46 |
| B_oracle | thinking | 20 | 0 | 0 | 20 |
| C0 | baseline | 1 | 0 | 0 | 1 |
| C0 | few-shot | 49 | 0 | 0 | 49 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | True | 6 | 1147 |
| baseline | A | True | False | 39 | 11376 |
| baseline | A | False | False | 15 | 4530 |
| baseline | B | True | True | 21 | 11051 |
| baseline | B | True | False | 24 | 13845 |
| baseline | B | False | False | 15 | 9512 |
| few-shot | A | True | True | 6 | 3917 |
| few-shot | A | True | False | 38 | 26831 |
| few-shot | A | False | False | 16 | 11551 |
| few-shot | B | True | True | 7 | 9906 |
| few-shot | B | True | False | 37 | 56009 |
| few-shot | B | False | False | 16 | 25250 |
| thinking | A | True | True | 7 | 10782 |
| thinking | A | True | False | 42 | 69609 |
| thinking | A | False | False | 11 | 32377 |
| thinking | B | True | True | 35 | 144538 |
| thinking | B | True | False | 14 | 58996 |
| thinking | B | False | False | 11 | 60529 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 15 | 0 |
| few-shot | 16 | 0 |
| thinking | 11 | 0 |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 0.7368 | 0.7895 | -0.05263 | -0.2118 | 0.1053 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 684.3 | 492.9 | 191.4 | 32.4 | 519.1 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 342.1 | 207.5 | 134.6 | 52.63 | 315 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 3.024 | 1.843 | 1.182 | 0.4543 | 2.789 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 504.2 | 389.2 | 115.1 | 63.05 | 190.9 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 252.1 | 163.8 | 88.26 | 52.95 | 135.4 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 2.228 | 1.455 | 0.7737 | 0.4626 | 1.194 | 19 | 14 | 15 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.7073 | 0.7317 | -0.02439 | -0.122 | 0.04878 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 362.3 | 322 | 40.34 | 2.225 | 90.96 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 176.4 | 128.4 | 47.98 | 26.68 | 77.32 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.547 | 1.141 | 0.4064 | 0.2218 | 0.6641 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 256.3 | 235.6 | 20.68 | 9.609 | 32.39 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 124.8 | 93.98 | 30.8 | 20.49 | 42.05 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.095 | 0.8349 | 0.2597 | 0.171 | 0.3567 | 41 | 29 | 30 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.7167 | 0.75 | -0.03333 | -0.1167 | 0.05 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 467.1 | 379 | 88.18 | 32.27 | 172.4 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 230.4 | 154.8 | 75.57 | 44.78 | 121 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.028 | 1.375 | 0.6534 | 0.3826 | 1.058 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 334.8 | 284.2 | 50.57 | 28.5 | 77.92 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 165.1 | 116.1 | 49 | 33.75 | 66.57 | 60 | 43 | 45 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.454 | 1.031 | 0.4224 | 0.2872 | 0.5792 | 60 | 43 | 45 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 0.05263 | 0.8421 | -0.7895 | -0.9474 | -0.5789 | 19 | 1 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 1.562e+04 | 903.8 | 1.472e+04 | 3041 | 1.59e+04 | 19 | 1 | 16 | 713 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 1636 | 80.5 | 1556 | 307.2 | 1842 | 19 | 1 | 16 | 713 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 17.38 | 0.8838 | 16.5 | 3.292 | 19.17 | 19 | 1 | 16 | 713 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 822.2 | 761.1 | 61.11 | 31.94 | 99.21 | 19 | 1 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 86.11 | 67.79 | 18.32 | 6.366 | 30.95 | 19 | 1 | 16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 0.9147 | 0.7442 | 0.1705 | 0.06277 | 0.284 | 19 | 1 | 16 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | 0.1707 | 0.6829 | -0.5122 | -0.6829 | -0.3171 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | 4147 | 994.2 | 3152 | 1388 | 8844 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | 541.6 | 101.6 | 440 | 191.7 | 1309 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | 5.504 | 1.081 | 4.423 | 1.925 | 13.04 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | 708 | 679 | 28.98 | 18.34 | 40.93 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | 92.46 | 69.37 | 23.1 | 13.12 | 34.56 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | 0.9397 | 0.738 | 0.2017 | 0.1149 | 0.3009 | 41 | 7 | 28 | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 0.1333 | 0.7333 | -0.6 | -0.7333 | -0.45 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 5581 | 961.3 | 4620 | 2319 | 1.397e+04 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 678.4 | 93.91 | 584.5 | 280.9 | 1765 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 6.988 | 1.009 | 5.979 | 2.893 | 18.04 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 744.1 | 705 | 39.15 | 26.05 | 53.8 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 90.45 | 68.87 | 21.58 | 13.37 | 30.37 | 60 | 8 | 44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 0.9318 | 0.74 | 0.1918 | 0.1208 | 0.2683 | 60 | 8 | 44 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.8421 | 0.8947 | -0.05263 | -0.1579 | 0 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 4778 | 2613 | 2166 | 1028 | 3899 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 4484 | 2365 | 2119 | 987.2 | 3831 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 41.9 | 21.22 | 20.67 | 9.244 | 38.04 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 4024 | 2338 | 1686 | 796.3 | 2794 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3776 | 2116 | 1660 | 775.5 | 2774 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 35.28 | 18.99 | 16.29 | 7.294 | 27.87 | 19 | 16 | 17 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7561 | 0.7805 | -0.02439 | -0.07317 | 0 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3113 | 2136 | 976.6 | 416.2 | 1764 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 2944 | 1960 | 984.3 | 425.9 | 1775 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 26.42 | 17.23 | 9.188 | 3.892 | 16.7 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2354 | 1667 | 686.3 | 300.6 | 1149 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2226 | 1530 | 696.4 | 311.3 | 1160 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 19.98 | 13.45 | 6.527 | 2.868 | 11.16 | 41 | 31 | 32 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7833 | 0.8167 | -0.03333 | -0.08333 | 0 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 3680 | 2301 | 1378 | 784.8 | 2141 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3468 | 2100 | 1368 | 780.9 | 2117 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 31.69 | 18.62 | 13.07 | 7.166 | 20.64 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 2882 | 1879 | 1003 | 581.7 | 1514 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2717 | 1715 | 1001 | 577.5 | 1509 | 60 | 47 | 49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 24.82 | 15.2 | 9.62 | 5.427 | 14.75 | 60 | 47 | 49 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0 | 0.7368 | -0.7368 | -0.8947 | -0.5263 | 19 | 0 | 14 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | nan | 684.3 | nan | nan | nan | 19 | 0 | 14 | 2000 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | nan | 342.1 | nan | nan | nan | 19 | 0 | 14 | 2000 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | nan | 3.954 | nan | nan | nan | 19 | 0 | 14 | 2000 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.1463 | 0.7073 | -0.561 | -0.7073 | -0.4146 | 41 | 6 | 29 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1610 | 362.3 | 1248 | 540.9 | 4515 | 41 | 6 | 29 | 2 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 642.2 | 176.4 | 465.8 | 178.7 | 1784 | 41 | 6 | 29 | 2 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 11.32 | 2.57 | 8.746 | 3.986 | 30.89 | 41 | 6 | 29 | 2 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.1 | 0.7167 | -0.6167 | -0.7338 | -0.5 | 60 | 6 | 43 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 2842 | 467.1 | 2375 | 1083 | 8290 | 60 | 6 | 43 | 3 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 1161 | 230.4 | 930.6 | 399.3 | 3402 | 60 | 6 | 43 | 3 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 18.27 | 3.021 | 15.25 | 7.172 | 52.56 | 60 | 6 | 43 | 3 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.2105 | 0.7368 | -0.5263 | -0.7368 | -0.3158 | 19 | 4 | 14 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 3193 | 684.3 | 2508 | 986.1 | 1.229e+04 | 19 | 4 | 14 | 26 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 1272 | 342.1 | 930.1 | 326.9 | 4849 | 19 | 4 | 14 | 26 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 16.06 | 3.954 | 12.11 | 4.612 | 60.39 | 19 | 4 | 14 | 26 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.4146 | 0.7073 | -0.2927 | -0.439 | -0.1463 | 41 | 17 | 29 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 1273 | 362.3 | 910.5 | 590.8 | 1536 | 41 | 17 | 29 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 470.8 | 176.4 | 294.4 | 174.7 | 531.2 | 41 | 17 | 29 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 7.522 | 2.57 | 4.952 | 2.94 | 9.102 | 41 | 17 | 29 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.35 | 0.7167 | -0.3667 | -0.5 | -0.25 | 60 | 21 | 43 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 1638 | 467.1 | 1171 | 757 | 2055 | 60 | 21 | 43 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 623.4 | 230.4 | 393.1 | 236.2 | 733.5 | 60 | 21 | 43 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 9.148 | 3.021 | 6.128 | 3.699 | 11.26 | 60 | 21 | 43 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0 | 0.2632 | -0.2632 | -0.4737 | -0.1053 | 19 | 0 | 5 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 1020 | nan | nan | nan | 19 | 0 | 5 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 342.4 | nan | nan | nan | 19 | 0 | 5 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | 6.837 | nan | nan | nan | 19 | 0 | 5 | 2000 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1951 | 0.4146 | -0.2195 | -0.3659 | -0.09756 | 41 | 8 | 17 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1698 | -1698 | -4599 | -548.6 | 41 | 8 | 17 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1212 | -1212 | -4046 | -178.6 | 41 | 8 | 17 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.917 | 15.3 | -11.38 | -39.6 | 0.5139 | 41 | 8 | 17 | 1 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1333 | 0.3667 | -0.2333 | -0.35 | -0.1333 | 60 | 8 | 22 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1544 | -1544 | -3680 | -617.3 | 60 | 8 | 22 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1014 | -1014 | -3004 | -201.9 | 60 | 8 | 22 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 5.594 | 13.38 | -7.783 | -27.61 | 4.003 | 60 | 8 | 22 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.05263 | 0.05263 | 0 | 0 | 0 | 19 | 1 | 1 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 1.446e+04 | 1.562e+04 | -1161 | -1782 | -222 | 19 | 1 | 1 | 713 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 1288 | 1636 | -348 | -553.7 | -48.1 | 19 | 1 | 1 | 713 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 28.35 | 27.43 | 0.922 | -2.303 | 3.793 | 19 | 1 | 1 | 713 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.122 | 0.1707 | -0.04878 | -0.1463 | 0.04878 | 41 | 5 | 7 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 5568 | 4147 | 1421 | -1795 | 1.051e+04 | 41 | 5 | 7 | 16 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 568.8 | 541.6 | 27.23 | -481.9 | 976.7 | 41 | 5 | 7 | 16 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 12.63 | 8.67 | 3.958 | -3.435 | 24.06 | 41 | 5 | 7 | 16 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1 | 0.1333 | -0.03333 | -0.1 | 0.03333 | 60 | 6 | 8 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 7050 | 5581 | 1469 | -2744 | 1.37e+04 | 60 | 6 | 8 | 3 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 688.7 | 678.4 | 10.29 | -532 | 1129 | 60 | 6 | 8 | 3 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 15.25 | 11.02 | 4.233 | -4.31 | 29.9 | 60 | 6 | 8 | 3 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.1053 | 0.05263 | 0.05263 | 0 | 0.1579 | 19 | 2 | 1 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 1.486e+04 | 1.562e+04 | -764.5 | -8014 | 1.438e+04 | 19 | 2 | 1 | 713 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 1458 | 1636 | -178 | -870 | 1394 | 19 | 2 | 1 | 713 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 24.51 | 27.43 | -2.925 | -14.96 | 22.56 | 19 | 2 | 1 | 713 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.122 | 0.1707 | -0.04878 | -0.122 | 0 | 41 | 5 | 7 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 1.229e+04 | 4147 | 8143 | 3857 | 4.811e+04 | 41 | 5 | 7 | 7 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 1316 | 541.6 | 774.4 | 312.8 | 4926 | 41 | 5 | 7 | 7 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 21.55 | 8.67 | 12.88 | 5.593 | 82.46 | 41 | 5 | 7 | 7 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.1167 | 0.1333 | -0.01667 | -0.06667 | 0.03333 | 60 | 7 | 8 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 1.302e+04 | 5581 | 7443 | 3064 | 2.346e+04 | 60 | 7 | 8 | 1 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 1357 | 678.4 | 678.2 | 198.4 | 2284 | 60 | 7 | 8 | 1 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 22.39 | 11.02 | 11.38 | 3.408 | 38.11 | 60 | 7 | 8 | 1 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0 | 0.1053 | -0.1053 | -0.2632 | 0 | 19 | 0 | 2 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 7655 | nan | nan | nan | 19 | 0 | 2 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 830.5 | nan | nan | nan | 19 | 0 | 2 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 17.74 | nan | nan | nan | 19 | 0 | 2 | 2000 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1951 | 0.2439 | -0.04878 | -0.122 | 0 | 41 | 8 | 10 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 3450 | -3450 | -7075 | -2183 | 41 | 8 | 10 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 410.1 | -410.1 | -930.4 | -234 | 41 | 8 | 10 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.917 | 8.125 | -4.208 | -10.02 | -1.861 | 41 | 8 | 10 | 1 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1333 | 0.2 | -0.06667 | -0.1333 | -0.01667 | 60 | 8 | 12 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 4150 | -4150 | -8322 | -2636 | 60 | 8 | 12 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 480.2 | -480.2 | -976.3 | -285 | 60 | 8 | 12 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 5.594 | 9.728 | -4.133 | -9.888 | -0.1078 | 60 | 8 | 12 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.05263 | 0.8421 | -0.7895 | -0.9474 | -0.6303 | 19 | 1 | 16 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 4.441e+04 | 4778 | 3.963e+04 | 5531 | 5.134e+04 | 19 | 1 | 16 | 713 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 4.021e+04 | 4484 | 3.572e+04 | 4770 | 4.764e+04 | 19 | 1 | 16 | 713 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 374.9 | 42.8 | 332.1 | 44.55 | 446.2 | 19 | 1 | 16 | 713 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1463 | 0.7561 | -0.6098 | -0.7561 | -0.4634 | 41 | 6 | 31 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 1.139e+04 | 3113 | 8280 | 3161 | 3.084e+04 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.045e+04 | 2944 | 7508 | 2791 | 2.818e+04 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 97.17 | 27.39 | 69.78 | 26.12 | 261.6 | 41 | 6 | 31 | 3 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1167 | 0.7833 | -0.6667 | -0.7833 | -0.55 | 60 | 7 | 47 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.611e+04 | 3680 | 1.243e+04 | 5260 | 3.924e+04 | 60 | 7 | 47 | 2 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.47e+04 | 3468 | 1.123e+04 | 4690 | 3.616e+04 | 60 | 7 | 47 | 2 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 136.8 | 32.63 | 104.2 | 43.42 | 334.8 | 60 | 7 | 47 | 2 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.5263 | 0.8421 | -0.3158 | -0.5789 | -0.05263 | 19 | 10 | 16 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 9121 | 4778 | 4342 | 1431 | 1.14e+04 | 19 | 10 | 16 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 8372 | 4484 | 3888 | 1188 | 1.043e+04 | 19 | 10 | 16 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 77.24 | 42.8 | 34.44 | 9.487 | 94.04 | 19 | 10 | 16 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.6098 | 0.7561 | -0.1463 | -0.2683 | -0.02439 | 41 | 25 | 31 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 6914 | 3113 | 3801 | 2461 | 5753 | 41 | 25 | 31 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 6379 | 2944 | 3435 | 2165 | 5252 | 41 | 25 | 31 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 58.54 | 27.39 | 31.16 | 19.44 | 48.02 | 41 | 25 | 31 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.5833 | 0.7833 | -0.2 | -0.3167 | -0.08333 | 60 | 35 | 47 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 7545 | 3680 | 3865 | 2609 | 5591 | 60 | 35 | 47 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 6948 | 3468 | 3480 | 2303 | 5058 | 60 | 35 | 47 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 63.89 | 32.63 | 31.25 | 20.4 | 45.84 | 60 | 35 | 47 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0 | 0.4737 | -0.4737 | -0.6842 | -0.2632 | 19 | 0 | 9 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 6628 | nan | nan | nan | 19 | 0 | 9 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 6260 | nan | nan | nan | 19 | 0 | 9 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | 58.78 | nan | nan | nan | 19 | 0 | 9 | 2000 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1951 | 0.6341 | -0.439 | -0.6098 | -0.2683 | 41 | 8 | 26 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4601 | -4601 | -6470 | -3397 | 41 | 8 | 26 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4289 | -4289 | -6082 | -3137 | 41 | 8 | 26 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.917 | 41.17 | -37.25 | -52.78 | -25.85 | 41 | 8 | 26 | 1 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1333 | 0.5833 | -0.45 | -0.5833 | -0.3167 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 5122 | -5122 | -6856 | -3978 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4796 | -4796 | -6445 | -3701 | 60 | 8 | 35 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 5.594 | 45.7 | -40.1 | -54.52 | -28.81 | 60 | 8 | 35 | 0 |

## RQ3: thinking and few-shot against baseline

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.05263 | 0.7368 | -0.6842 | -0.8947 | -0.4737 | 19 | 1 | 14 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1.562e+04 | 684.3 | 1.494e+04 | 3249 | 1.584e+04 | 19 | 1 | 14 | 713 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 1636 | 342.1 | 1294 | 81.21 | 1478 | 19 | 1 | 14 | 713 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 27.43 | 3.954 | 23.48 | 3.22 | 25.21 | 19 | 1 | 14 | 713 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.1707 | 0.7073 | -0.5366 | -0.6829 | -0.3902 | 41 | 7 | 29 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 4147 | 362.3 | 3784 | 2064 | 9449 | 41 | 7 | 29 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 541.6 | 176.4 | 365.2 | 130.3 | 1215 | 41 | 7 | 29 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 8.67 | 2.57 | 6.1 | 2.567 | 18.49 | 41 | 7 | 29 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.1333 | 0.7167 | -0.5833 | -0.7 | -0.45 | 60 | 8 | 43 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 5581 | 467.1 | 5114 | 2888 | 1.445e+04 | 60 | 8 | 43 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 678.4 | 230.4 | 448 | 159.4 | 1614 | 60 | 8 | 43 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 11.02 | 3.021 | 7.995 | 3.542 | 26.49 | 60 | 8 | 43 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.8421 | 0.7368 | 0.1053 | -0.1053 | 0.3158 | 19 | 16 | 14 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 4778 | 684.3 | 4094 | 2342 | 6942 | 19 | 16 | 14 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 4484 | 342.1 | 4142 | 2392 | 7041 | 19 | 16 | 14 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 42.8 | 3.954 | 38.85 | 21.46 | 67.91 | 19 | 16 | 14 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7561 | 0.7073 | 0.04878 | 0 | 0.122 | 41 | 31 | 29 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3113 | 362.3 | 2750 | 1876 | 3974 | 41 | 31 | 29 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 2944 | 176.4 | 2768 | 1890 | 4005 | 41 | 31 | 29 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 27.39 | 2.57 | 24.82 | 16.64 | 36.45 | 41 | 31 | 29 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7833 | 0.7167 | 0.06667 | 0 | 0.15 | 60 | 47 | 43 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 3680 | 467.1 | 3213 | 2295 | 4334 | 60 | 47 | 43 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3468 | 230.4 | 3238 | 2323 | 4371 | 60 | 47 | 43 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 32.63 | 3.021 | 29.61 | 20.8 | 40.72 | 60 | 47 | 43 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1 | 0 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 1.446e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 1288 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 28.35 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.122 | 0.1463 | -0.02439 | -0.09756 | 0.04878 | 41 | 5 | 6 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 5568 | 1610 | 3958 | 1674 | 1.248e+04 | 41 | 5 | 6 | 16 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 568.8 | 642.2 | -73.37 | -808.8 | 791.5 | 41 | 5 | 6 | 16 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 12.63 | 11.32 | 1.312 | -10.5 | 21.03 | 41 | 5 | 6 | 16 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.1 | 0.1 | 0 | -0.06667 | 0.06667 | 60 | 6 | 6 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 7050 | 2842 | 4208 | 692.8 | 1.703e+04 | 60 | 6 | 6 | 5 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 688.7 | 1161 | -472.3 | -2378 | 448.5 | 60 | 6 | 6 | 5 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 15.25 | 18.27 | -3.025 | -27.07 | 19.22 | 60 | 6 | 6 | 5 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1 | 0 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 4.441e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 4.021e+04 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 374.9 | nan | nan | nan | nan | 19 | 1 | 0 | 2000 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.1463 | 0.1463 | 0 | -0.07317 | 0.07317 | 41 | 6 | 6 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 1.139e+04 | 1610 | 9783 | 5237 | 3.04e+04 | 41 | 6 | 6 | 3 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 1.045e+04 | 642.2 | 9810 | 5292 | 2.973e+04 | 41 | 6 | 6 | 3 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 97.17 | 11.32 | 85.85 | 46.09 | 264.2 | 41 | 6 | 6 | 3 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.1167 | 0.1 | 0.01667 | -0.03333 | 0.08333 | 60 | 7 | 6 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 1.611e+04 | 2842 | 1.327e+04 | 6891 | 3.681e+04 | 60 | 7 | 6 | 4 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 1.47e+04 | 1161 | 1.354e+04 | 7311 | 3.708e+04 | 60 | 7 | 6 | 4 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 136.8 | 18.27 | 118.6 | 62.58 | 331.5 | 60 | 7 | 6 | 4 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.1053 | 0.2105 | -0.1053 | -0.3158 | 0.1053 | 19 | 2 | 4 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 1.486e+04 | 3193 | 1.166e+04 | 1348 | 2.769e+04 | 19 | 2 | 4 | 251 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 1458 | 1272 | 185.8 | -3298 | 2104 | 19 | 2 | 4 | 251 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 24.51 | 16.06 | 8.446 | -35.86 | 38.34 | 19 | 2 | 4 | 251 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.122 | 0.4146 | -0.2927 | -0.439 | -0.1707 | 41 | 5 | 17 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 1.229e+04 | 1273 | 1.102e+04 | 5399 | 5.949e+04 | 41 | 5 | 17 | 7 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 1316 | 470.8 | 845.2 | 252.9 | 5722 | 41 | 5 | 17 | 7 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 21.55 | 7.522 | 14.02 | 4.515 | 94.84 | 41 | 5 | 17 | 7 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.1167 | 0.35 | -0.2333 | -0.35 | -0.1167 | 60 | 7 | 21 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 1.302e+04 | 1638 | 1.139e+04 | 6055 | 2.916e+04 | 60 | 7 | 21 | 1 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 1357 | 623.4 | 733.1 | 171.7 | 2828 | 60 | 7 | 21 | 1 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 22.39 | 9.148 | 13.24 | 4.202 | 45.37 | 60 | 7 | 21 | 1 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.5263 | 0.2105 | 0.3158 | 0.05263 | 0.5789 | 19 | 10 | 4 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 9121 | 3193 | 5928 | -3750 | 1.354e+04 | 19 | 10 | 4 | 26 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 8372 | 1272 | 7100 | 2728 | 1.434e+04 | 19 | 10 | 4 | 26 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 77.24 | 16.06 | 61.18 | 10.91 | 130.4 | 19 | 10 | 4 | 26 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.6098 | 0.4146 | 0.1951 | 0.04878 | 0.3659 | 41 | 25 | 17 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 6914 | 1273 | 5641 | 4180 | 7765 | 41 | 25 | 17 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 6379 | 470.8 | 5908 | 4429 | 8111 | 41 | 25 | 17 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 58.54 | 7.522 | 51.02 | 37.86 | 70.5 | 41 | 25 | 17 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.5833 | 0.35 | 0.2333 | 0.1 | 0.3667 | 60 | 35 | 21 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 7545 | 1638 | 5906 | 4425 | 7974 | 60 | 35 | 21 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 6948 | 623.4 | 6325 | 4872 | 8338 | 60 | 35 | 21 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 63.89 | 9.148 | 54.74 | 41.5 | 73.28 | 60 | 35 | 21 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.1053 | 0.2632 | -0.1579 | -0.3158 | 0 | 19 | 2 | 5 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 7655 | 1020 | 6635 | 2329 | 1.449e+04 | 19 | 2 | 5 | 247 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 830.5 | 342.4 | 488.1 | -20.93 | 1420 | 19 | 2 | 5 | 247 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 17.74 | 6.837 | 10.9 | 1.028 | 29.69 | 19 | 2 | 5 | 247 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.2439 | 0.4146 | -0.1707 | -0.2927 | -0.07317 | 41 | 10 | 17 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 3450 | 1698 | 1752 | -718.4 | 5165 | 41 | 10 | 17 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 410.1 | 1212 | -801.9 | -3483 | 391.7 | 41 | 10 | 17 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 8.125 | 15.3 | -7.176 | -34.36 | 6.798 | 41 | 10 | 17 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.2 | 0.3667 | -0.1667 | -0.2667 | -0.08333 | 60 | 12 | 22 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 4150 | 1544 | 2607 | 632 | 6417 | 60 | 12 | 22 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 480.2 | 1014 | -534.2 | -2414 | 486 | 60 | 12 | 22 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 9.728 | 13.38 | -3.65 | -22.76 | 9.261 | 60 | 12 | 22 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.4737 | 0.2632 | 0.2105 | 0.05263 | 0.4211 | 19 | 9 | 5 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 6628 | 1020 | 5608 | 3114 | 1.051e+04 | 19 | 9 | 5 | 7 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 6260 | 342.4 | 5918 | 3695 | 1.095e+04 | 19 | 9 | 5 | 7 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 58.78 | 6.837 | 51.94 | 30.17 | 97.32 | 19 | 9 | 5 | 7 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6341 | 0.4146 | 0.2195 | 0.07317 | 0.3659 | 41 | 26 | 17 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4601 | 1698 | 2903 | 170.1 | 5122 | 41 | 26 | 17 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 4289 | 1212 | 3077 | 419.9 | 5326 | 41 | 26 | 17 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 41.17 | 15.3 | 25.87 | -1.461 | 47.77 | 41 | 26 | 17 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.5833 | 0.3667 | 0.2167 | 0.1167 | 0.3333 | 60 | 35 | 22 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 5122 | 1544 | 3578 | 1490 | 5507 | 60 | 35 | 22 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 4796 | 1014 | 3782 | 1789 | 5744 | 60 | 35 | 22 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 45.7 | 13.38 | 32.32 | 11.38 | 50.97 | 60 | 35 | 22 | 0 |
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
| 2048 | baseline | C0 | 0.7167 | 43 | 467.1 | 230.4 | 3.021 | 0 |
| 2048 | baseline | A | 0.1 | 6 | 2842 | 1161 | 18.27 | 0 |
| 2048 | baseline | B | 0.35 | 21 | 1638 | 623.4 | 9.148 | 0 |
| 2048 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 2048 | baseline | B_oracle | 0.3667 | 22 | 892 | 362.7 | 6.7 | 0.01667 |
| 2048 | few-shot | C0 | 0.1333 | 8 | 5581 | 678.4 | 11.02 | 0 |
| 2048 | few-shot | A | 0.1 | 6 | 7050 | 688.7 | 15.25 | 0 |
| 2048 | few-shot | B | 0.1167 | 7 | 1.302e+04 | 1357 | 22.39 | 0 |
| 2048 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 2048 | few-shot | B_oracle | 0.2 | 12 | 4150 | 480.2 | 9.728 | 0 |
| 2048 | thinking | C0 | 0.5 | 30 | 3559 | 3228 | 29.62 | 0.45 |
| 2048 | thinking | A | 0.08333 | 5 | 1.829e+04 | 1.632e+04 | 150.3 | 0.2667 |
| 2048 | thinking | B | 0.25 | 15 | 1.12e+04 | 1.005e+04 | 91.25 | 0.3365 |
| 2048 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 2048 | thinking | B_oracle | 0.2167 | 13 | 8439 | 7562 | 71.04 | 0.5333 |
| 4096 | baseline | C0 | 0.7167 | 43 | 467.1 | 230.4 | 3.021 | 0 |
| 4096 | baseline | A | 0.1 | 6 | 2842 | 1161 | 18.27 | 0 |
| 4096 | baseline | B | 0.35 | 21 | 1638 | 623.4 | 9.148 | 0 |
| 4096 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 4096 | baseline | B_oracle | 0.3667 | 22 | 985.1 | 455.8 | 7.654 | 0.01667 |
| 4096 | few-shot | C0 | 0.1333 | 8 | 5581 | 678.4 | 11.02 | 0 |
| 4096 | few-shot | A | 0.1 | 6 | 7050 | 688.7 | 15.25 | 0 |
| 4096 | few-shot | B | 0.1167 | 7 | 1.302e+04 | 1357 | 22.39 | 0 |
| 4096 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 4096 | few-shot | B_oracle | 0.2 | 12 | 4150 | 480.2 | 9.728 | 0 |
| 4096 | thinking | C0 | 0.7 | 42 | 3350 | 3113 | 28.86 | 0.15 |
| 4096 | thinking | A | 0.1167 | 7 | 1.543e+04 | 1.402e+04 | 130.2 | 0.01667 |
| 4096 | thinking | B | 0.5167 | 31 | 8034 | 7366 | 67.3 | 0.08403 |
| 4096 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 4096 | thinking | B_oracle | 0.4667 | 28 | 5512 | 5104 | 48.32 | 0.1833 |
| 8192 | baseline | C0 | 0.7167 | 43 | 467.1 | 230.4 | 3.021 | 0 |
| 8192 | baseline | A | 0.1 | 6 | 2842 | 1161 | 18.27 | 0 |
| 8192 | baseline | B | 0.35 | 21 | 1638 | 623.4 | 9.148 | 0 |
| 8192 | baseline | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 8192 | baseline | B_oracle | 0.3667 | 22 | 1171 | 642 | 9.562 | 0.01667 |
| 8192 | few-shot | C0 | 0.1333 | 8 | 5581 | 678.4 | 11.02 | 0 |
| 8192 | few-shot | A | 0.1 | 6 | 7050 | 688.7 | 15.25 | 0 |
| 8192 | few-shot | B | 0.1167 | 7 | 1.302e+04 | 1357 | 22.39 | 0 |
| 8192 | few-shot | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 8192 | few-shot | B_oracle | 0.2 | 12 | 4150 | 480.2 | 9.728 | 0 |
| 8192 | thinking | C0 | 0.75 | 45 | 3586 | 3365 | 31.46 | 0.05 |
| 8192 | thinking | A | 0.1167 | 7 | 1.601e+04 | 1.46e+04 | 135.8 | 0.01667 |
| 8192 | thinking | B | 0.5833 | 35 | 7462 | 6870 | 63.15 | 0.008403 |
| 8192 | thinking | A_oracle | 0.1333 | 8 | 0 | 0 | 5.594 | 0 |
| 8192 | thinking | B_oracle | 0.55 | 33 | 5251 | 4906 | 46.63 | 0.05 |

## Python drafts

Thinking-mode C0 traces (RQ1) and B and B_oracle (BO) traces (RQ2) per configuration: the share with a Python draft, and draft tokens as a share of reasoning tokens (§6.3). Pooled over runs.

| question | kind | config | traces | drafted | draft_rate | draft_tokens | reasoning_tokens | token_share |
|---|---|---|---|---|---|---|---|---|
| RQ1 | C0 | thinking | 60 | 0 | 0 | 0 | 153881 | 0 |
| RQ2 | B | thinking | 60 | 7 | 0.1167 | 295 | 133930 | 0.002203 |
| RQ2 | BO | thinking | 60 | 13 | 0.2167 | 1060 | 161255 | 0.006573 |

### Drafted vs not drafted, within task

Tasks with both drafted and non-drafted runs of the same kind and configuration: mean reasoning tokens and pass rate, each averaged per task first and then over tasks.

_none_
