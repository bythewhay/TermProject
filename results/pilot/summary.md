# Analysis summary

Run directories: runs/pilot-01, runs/pilot-02/run-2. Runs: 1, 2. 60 tasks, 1800 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 19 | 14/13 | 0.7105 | 0.7368; 0.6842 | 0.6842 to 0.7368 | 710.3 | 684.3; 736.4 | 684.3 to 736.4 | 355 | 342.1; 367.9 | 342.1 to 367.9 | 4.092 | 3.954; 4.229 | 3.954 to 4.229 | 2.308 | -; 2.308 | 2.308 to 2.308 | 0 | 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 41 | 29/27 | 0.6829 | 0.7073; 0.6585 | 0.6585 to 0.7073 | 376.8 | 362.3; 391.3 | 362.3 to 391.3 | 184 | 176.4; 191.7 | 176.4 to 191.7 | 2.662 | 2.57; 2.754 | 2.57 to 2.754 | 1.225 | -; 1.225 | 1.225 to 1.225 | 0 | 0; 0 | 0 to 0 |
| baseline | C0 | combined | 60 | 43/40 | 0.6917 | 0.7167; 0.6667 | 0.6667 to 0.7167 | 485.3 | 467.1; 503.5 | 467.1 to 503.5 | 239.7 | 230.4; 248.9 | 230.4 to 248.9 | 3.127 | 3.021; 3.233 | 3.021 to 3.233 | 1.568 | -; 1.568 | 1.568 to 1.568 | 0 | 0; 0 | 0 to 0 |
| baseline | A | humaneval | 19 | 0/0 | 0 | 0; 0 | 0 to 0 |  | -; - |  |  | -; - |  |  | -; - |  | 2.884 | -; 2.884 | 2.884 to 2.884 | 0 | 0; 0 | 0 to 0 |
| baseline | A | mbpp | 41 | 6/5 | 0.1341 | 0.1463; 0.122 | 0.122 to 0.1463 | 1771 | 1610; 1933 | 1610 to 1933 | 707 | 642.2; 771.8 | 642.2 to 771.8 | 12.43 | 11.32; 13.54 | 11.32 to 13.54 | 2.353 | -; 2.353 | 2.353 to 2.353 | 0 | 0; 0 | 0 to 0 |
| baseline | A | combined | 60 | 6/5 | 0.09167 | 0.1; 0.08333 | 0.08333 to 0.1 | 3126 | 2842; 3410 | 2842 to 3410 | 1277 | 1161; 1393 | 1161 to 1393 | 20.12 | 18.27; 21.97 | 18.27 to 21.97 | 2.521 | -; 2.521 | 2.521 to 2.521 | 0 | 0; 0 | 0 to 0 |
| baseline | B | humaneval | 19 | 4/4 | 0.2105 | 0.2105; 0.2105 | 0.2105 to 0.2105 | 3175 | 3193; 3157 | 3157 to 3193 | 1255 | 1272; 1238 | 1238 to 1272 | 15.93 | 16.06; 15.81 | 15.81 to 16.06 | 3.294 | -; 3.294 | 3.294 to 3.294 | 0 | 0; 0 | 0 to 0 |
| baseline | B | mbpp | 41 | 17/17 | 0.4146 | 0.4146; 0.4146 | 0.4146 to 0.4146 | 1270 | 1273; 1267 | 1267 to 1273 | 468.6 | 470.8; 466.4 | 466.4 to 470.8 | 7.504 | 7.522; 7.486 | 7.486 to 7.522 | 2.768 | -; 2.768 | 2.768 to 2.768 | 0 | 0; 0 | 0 to 0 |
| baseline | B | combined | 60 | 21/21 | 0.35 | 0.35; 0.35 | 0.35 to 0.35 | 1633 | 1638; 1627 | 1627 to 1638 | 618.4 | 623.4; 613.3 | 613.3 to 623.4 | 9.11 | 9.148; 9.071 | 9.071 to 9.148 | 2.934 | -; 2.934 | 2.934 to 2.934 | 0 | 0; 0 | 0 to 0 |
| baseline | A_oracle | humaneval | 19 | 0/0 | 0 | 0; 0 | 0 to 0 |  | -; - |  |  | -; - |  |  | -; - |  | 1.325 | 1.305; 1.346 | 1.305 to 1.346 | 0 | 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 41 | 8/8 | 0.1951 | 0.1951; 0.1951 | 0.1951 to 0.1951 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 3.937 | 3.917; 3.958 | 3.917 to 3.958 | 1.324 | 1.307; 1.341 | 1.307 to 1.341 | 0 | 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 60 | 8/8 | 0.1333 | 0.1333; 0.1333 | 0.1333 to 0.1333 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 5.627 | 5.594; 5.659 | 5.594 to 5.659 | 1.324 | 1.307; 1.342 | 1.307 to 1.342 | 0 | 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 19 | 5/4 | 0.2368 | 0.2632; 0.2105 | 0.2105 to 0.2632 | 1152 | 1020; 1283 | 1020 to 1283 | 388.6 | 342.4; 434.8 | 342.4 to 434.8 | 7.728 | 6.837; 8.618 | 6.837 to 8.618 | 1.761 | -; 1.761 | 1.761 to 1.761 | 0 | 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 41 | 17/19 | 0.439 | 0.4146; 0.4634 | 0.4146 to 0.4634 | 1611 | 1698; 1524 | 1524 to 1698 | 1151 | 1212; 1089 | 1089 to 1212 | 14.53 | 15.3; 13.76 | 13.76 to 15.3 | 5.959 | -; 5.959 | 5.959 to 5.959 | 0.02439 | 0.02439; 0.02439 | 0.02439 to 0.02439 |
| baseline | B_oracle | combined | 60 | 22/23 | 0.375 | 0.3667; 0.3833 | 0.3667 to 0.3833 | 1513 | 1544; 1482 | 1482 to 1544 | 994.8 | 1014; 975.3 | 975.3 to 1014 | 13.12 | 13.38; 12.86 | 12.86 to 13.38 | 4.63 | -; 4.63 | 4.63 to 4.63 | 0.01667 | 0.01667; 0.01667 | 0.01667 to 0.01667 |
| few-shot | C0 | humaneval | 19 | 1/13 | 0.3684 | 0.05263; 0.6842 | 0.05263 to 0.6842 | 8439 | 1.562e+04; 1256 | 1256 to 1.562e+04 | 890.4 | 1636; 144.8 | 144.8 to 1636 | 14.97 | 27.43; 2.499 | 2.499 to 27.43 | 1.164 | -; 1.164 | 1.164 to 1.164 | 0 | 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 41 | 7/25 | 0.3902 | 0.1707; 0.6098 | 0.1707 to 0.6098 | 2681 | 4147; 1215 | 1215 to 4147 | 353.8 | 541.6; 166.1 | 166.1 to 541.6 | 5.715 | 8.67; 2.76 | 2.76 to 8.67 | 1.123 | -; 1.123 | 1.123 to 1.123 | 0 | 0; 0 | 0 to 0 |
| few-shot | C0 | combined | 60 | 8/38 | 0.3833 | 0.1333; 0.6333 | 0.1333 to 0.6333 | 3405 | 5581; 1229 | 1229 to 5581 | 418.6 | 678.4; 158.8 | 158.8 to 678.4 | 6.843 | 11.02; 2.671 | 2.671 to 11.02 | 1.136 | -; 1.136 | 1.136 to 1.136 | 0 | 0; 0 | 0 to 0 |
| few-shot | A | humaneval | 19 | 1/1 | 0.05263 | 0.05263; 0.05263 | 0.05263 to 0.05263 | 1.445e+04 | 1.446e+04; 1.443e+04 | 1.443e+04 to 1.446e+04 | 1274 | 1288; 1259 | 1259 to 1288 | 28.42 | 28.35; 28.49 | 28.35 to 28.49 | 2.239 | -; 2.239 | 2.239 to 2.239 | 0 | 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 41 | 5/5 | 0.122 | 0.122; 0.122 | 0.122 to 0.122 | 5568 | 5568; 5569 | 5568 to 5569 | 569.5 | 568.8; 570.2 | 568.8 to 570.2 | 12.63 | 12.63; 12.63 | 12.63 to 12.63 | 2.229 | -; 2.229 | 2.229 to 2.229 | 0 | 0; 0 | 0 to 0 |
| few-shot | A | combined | 60 | 6/6 | 0.1 | 0.1; 0.1 | 0.1 to 0.1 | 7048 | 7050; 7046 | 7046 to 7050 | 686.8 | 688.7; 685 | 685 to 688.7 | 15.26 | 15.25; 15.27 | 15.25 to 15.27 | 2.232 | -; 2.232 | 2.232 to 2.232 | 0 | 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 19 | 2/11 | 0.3421 | 0.1053; 0.5789 | 0.1053 to 0.5789 | 8803 | 1.486e+04; 2749 | 2749 to 1.486e+04 | 865.8 | 1458; 273.6 | 273.6 to 1458 | 14.63 | 24.51; 4.759 | 4.759 to 24.51 | 2.786 | -; 2.786 | 2.786 to 2.786 | 0 | 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 41 | 5/27 | 0.3902 | 0.122; 0.6585 | 0.122 to 0.6585 | 7308 | 1.229e+04; 2325 | 2325 to 1.229e+04 | 786.4 | 1316; 256.8 | 256.8 to 1316 | 13.01 | 21.55; 4.482 | 4.482 to 21.55 | 2.836 | -; 2.836 | 2.836 to 2.836 | 0 | 0; 0 | 0 to 0 |
| few-shot | B | combined | 60 | 7/38 | 0.375 | 0.1167; 0.6333 | 0.1167 to 0.6333 | 7736 | 1.302e+04; 2448 | 2448 to 1.302e+04 | 809.1 | 1357; 261.7 | 261.7 to 1357 | 13.48 | 22.39; 4.562 | 4.562 to 22.39 | 2.82 | -; 2.82 | 2.82 to 2.82 | 0 | 0; 0 | 0 to 0 |
| few-shot | A_oracle | humaneval | 19 | 0/0 | 0 | 0; 0 | 0 to 0 |  | -; - |  |  | -; - |  |  | -; - |  | 1.325 | 1.305; 1.346 | 1.305 to 1.346 | 0 | 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 41 | 8/8 | 0.1951 | 0.1951; 0.1951 | 0.1951 to 0.1951 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 3.937 | 3.917; 3.958 | 3.917 to 3.958 | 1.324 | 1.307; 1.341 | 1.307 to 1.341 | 0 | 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 60 | 8/8 | 0.1333 | 0.1333; 0.1333 | 0.1333 to 0.1333 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 5.627 | 5.594; 5.659 | 5.594 to 5.659 | 1.324 | 1.307; 1.342 | 1.307 to 1.342 | 0 | 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 19 | 2/12 | 0.3684 | 0.1053; 0.6316 | 0.1053 to 0.6316 | 4488 | 7655; 1321 | 1321 to 7655 | 487.8 | 830.5; 145.2 | 145.2 to 830.5 | 10.48 | 17.74; 3.21 | 3.21 to 17.74 | 1.89 | -; 1.89 | 1.89 to 1.89 | 0 | 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 41 | 10/29 | 0.4756 | 0.2439; 0.7073 | 0.2439 to 0.7073 | 2338 | 3450; 1227 | 1227 to 3450 | 277.5 | 410.1; 144.9 | 144.9 to 410.1 | 5.81 | 8.125; 3.495 | 3.495 to 8.125 | 1.99 | -; 1.99 | 1.99 to 1.99 | 0 | 0; 0 | 0 to 0 |
| few-shot | B_oracle | combined | 60 | 12/41 | 0.4417 | 0.2; 0.6833 | 0.2 to 0.6833 | 2702 | 4150; 1254 | 1254 to 4150 | 312.6 | 480.2; 145 | 145 to 480.2 | 6.57 | 9.728; 3.412 | 3.412 to 9.728 | 1.958 | -; 1.958 | 1.958 to 1.958 | 0 | 0; 0 | 0 to 0 |
| thinking | C0 | humaneval | 19 | 16/11 | 0.7105 | 0.8421; 0.5789 | 0.5789 to 0.8421 | 6214 | 4778; 7649 | 4778 to 7649 | 5852 | 4484; 7221 | 4484 to 7221 | 55.87 | 42.8; 68.93 | 42.8 to 68.93 | 39.37 | -; 39.37 | 39.37 to 39.37 | 0.02632 | 0; 0.05263 | 0 to 0.05263 |
| thinking | C0 | mbpp | 41 | 31/31 | 0.7561 | 0.7561; 0.7561 | 0.7561 to 0.7561 | 3181 | 3113; 3250 | 3113 to 3250 | 3013 | 2944; 3081 | 2944 to 3081 | 27.99 | 27.39; 28.59 | 27.39 to 28.59 | 21.03 | -; 21.03 | 21.03 to 21.03 | 0 | 0; 0 | 0 to 0 |
| thinking | C0 | combined | 60 | 47/42 | 0.7417 | 0.7833; 0.7 | 0.7 to 0.7833 | 4041 | 3680; 4402 | 3680 to 4402 | 3817 | 3468; 4165 | 3468 to 4165 | 35.89 | 32.63; 39.16 | 32.63 to 39.16 | 26.84 | -; 26.84 | 26.84 to 26.84 | 0.008333 | 0; 0.01667 | 0 to 0.01667 |
| thinking | A | humaneval | 19 | 1/1 | 0.05263 | 0.05263; 0.05263 | 0.05263 to 0.05263 | 4.745e+04 | 4.441e+04; 5.049e+04 | 4.441e+04 to 5.049e+04 | 4.324e+04 | 4.021e+04; 4.628e+04 | 4.021e+04 to 4.628e+04 | 407.6 | 374.9; 440.4 | 374.9 to 440.4 | 23.9 | -; 23.9 | 23.9 to 23.9 | 0 | 0; 0 | 0 to 0 |
| thinking | A | mbpp | 41 | 6/6 | 0.1463 | 0.1463; 0.1463 | 0.1463 to 0.1463 | 1.205e+04 | 1.139e+04; 1.27e+04 | 1.139e+04 to 1.27e+04 | 1.111e+04 | 1.045e+04; 1.176e+04 | 1.045e+04 to 1.176e+04 | 103.6 | 97.17; 110 | 97.17 to 110 | 16.8 | -; 16.8 | 16.8 to 16.8 | 0 | 0; 0 | 0 to 0 |
| thinking | A | combined | 60 | 7/7 | 0.1167 | 0.1167; 0.1167 | 0.1167 to 0.1167 | 1.71e+04 | 1.611e+04; 1.81e+04 | 1.611e+04 to 1.81e+04 | 1.57e+04 | 1.47e+04; 1.669e+04 | 1.47e+04 to 1.669e+04 | 147 | 136.8; 157.2 | 136.8 to 157.2 | 19.05 | -; 19.05 | 19.05 to 19.05 | 0 | 0; 0 | 0 to 0 |
| thinking | B | humaneval | 19 | 10/13 | 0.6053 | 0.5263; 0.6842 | 0.5263 to 0.6842 | 8871 | 9121; 8622 | 8622 to 9121 | 8208 | 8372; 8044 | 8044 to 8372 | 76.2 | 77.24; 75.16 | 75.16 to 77.24 | 51.29 | -; 51.29 | 51.29 to 51.29 | 0 | 0; 0 | 0 to 0 |
| thinking | B | mbpp | 41 | 25/23 | 0.5854 | 0.6098; 0.561 | 0.561 to 0.6098 | 7112 | 6914; 7311 | 6914 to 7311 | 6555 | 6379; 6731 | 6379 to 6731 | 60.33 | 58.54; 62.11 | 58.54 to 62.11 | 34.76 | -; 34.76 | 34.76 to 34.76 | 0 | 0; 0 | 0 to 0 |
| thinking | B | combined | 60 | 35/36 | 0.5917 | 0.5833; 0.6 | 0.5833 to 0.6 | 7664 | 7545; 7784 | 7545 to 7784 | 7077 | 6948; 7205 | 6948 to 7205 | 65.35 | 63.89; 66.82 | 63.89 to 66.82 | 40 | -; 40 | 40 to 40 | 0 | 0; 0 | 0 to 0 |
| thinking | A_oracle | humaneval | 19 | 0/0 | 0 | 0; 0 | 0 to 0 |  | -; - |  |  | -; - |  |  | -; - |  | 1.325 | 1.305; 1.346 | 1.305 to 1.346 | 0 | 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 41 | 8/8 | 0.1951 | 0.1951; 0.1951 | 0.1951 to 0.1951 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 3.937 | 3.917; 3.958 | 3.917 to 3.958 | 1.324 | 1.307; 1.341 | 1.307 to 1.341 | 0 | 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 60 | 8/8 | 0.1333 | 0.1333; 0.1333 | 0.1333 to 0.1333 | 0 | 0; 0 | 0 to 0 | 0 | 0; 0 | 0 to 0 | 5.627 | 5.594; 5.659 | 5.594 to 5.659 | 1.324 | 1.307; 1.342 | 1.307 to 1.342 | 0 | 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 19 | 9/7 | 0.4211 | 0.4737; 0.3684 | 0.3684 to 0.4737 | 7589 | 6628; 8551 | 6628 to 8551 | 7168 | 6260; 8077 | 6260 to 8077 | 67.19 | 58.78; 75.6 | 58.78 to 75.6 | 27.71 | -; 27.71 | 27.71 to 27.71 | 0 | 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 41 | 26/28 | 0.6585 | 0.6341; 0.6829 | 0.6341 to 0.6829 | 4349 | 4601; 4098 | 4098 to 4601 | 4049 | 4289; 3809 | 3809 to 4289 | 38.8 | 41.17; 36.43 | 36.43 to 41.17 | 24.4 | -; 24.4 | 24.4 to 24.4 | 0 | 0; 0 | 0 to 0 |
| thinking | B_oracle | combined | 60 | 35/35 | 0.5833 | 0.5833; 0.5833 | 0.5833 to 0.5833 | 5055 | 5122; 4989 | 4989 to 5122 | 4730 | 4796; 4663 | 4663 to 4796 | 44.98 | 45.7; 44.26 | 44.26 to 45.7 | 25.45 | -; 25.45 | 25.45 to 25.45 | 0 | 0; 0 | 0 to 0 |

## Tokens by kind

Totals, and the median over tasks of a task's mean over its runs.

| configuration | condition | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|
| baseline | C0 | 20362 | 0 | 19864 | 137 | 0 | 131.5 |
| baseline | A | 20174 | 0 | 13931 | 145 | 0 | 94.5 |
| baseline | B | 42596 | 0 | 25972 | 335.5 | 0 | 194.5 |
| baseline | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| baseline | B_oracle | 23293 | 0 | 44748 | 180.5 | 0 | 84.5 |
| few-shot | C0 | 79882 | 0 | 11463 | 633 | 0 | 81 |
| few-shot | A | 76334 | 0 | 8242 | 613 | 0 | 59.5 |
| few-shot | B | 164752 | 0 | 19439 | 1356 | 0 | 137 |
| few-shot | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| few-shot | B_oracle | 89533 | 0 | 11706 | 732.5 | 0 | 84.5 |
| thinking | C0 | 19882 | 320856 | 17092 | 133 | 1787 | 123 |
| thinking | A | 19694 | 207437 | 12313 | 141 | 1172 | 87 |
| thinking | B | 41715 | 477009 | 25570 | 333.8 | 3413 | 183.8 |
| thinking | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| thinking | B_oracle | 22813 | 317506 | 13560 | 176.5 | 2309 | 90.25 |

## Tokens by stage (per call)

Each condition's tokens split into its LLM calls, as totals and per-task medians.

| configuration | condition | call | calls | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | C0 | 120 | 20362 | 0 | 19864 | 137 | 0 | 131.5 |
| baseline | A | S1 | 120 | 20174 | 0 | 13931 | 145 | 0 | 94.5 |
| baseline | B | S1 | 120 | 20174 | 0 | 13931 | 145 | 0 | 94.5 |
| baseline | B | B | 120 | 22422 | 0 | 12041 | 180.5 | 0 | 89.25 |
| baseline | B_oracle | BO | 120 | 23293 | 0 | 44748 | 180.5 | 0 | 84.5 |
| few-shot | C0 | C0 | 120 | 79882 | 0 | 11463 | 633 | 0 | 81 |
| few-shot | A | S1 | 120 | 76334 | 0 | 8242 | 613 | 0 | 59.5 |
| few-shot | B | S1 | 120 | 76334 | 0 | 8242 | 613 | 0 | 59.5 |
| few-shot | B | B | 120 | 88418 | 0 | 11197 | 731 | 0 | 78.5 |
| few-shot | B_oracle | BO | 120 | 89533 | 0 | 11706 | 732.5 | 0 | 84.5 |
| thinking | C0 | C0 | 120 | 19882 | 320856 | 17092 | 133 | 1787 | 123 |
| thinking | A | S1 | 120 | 19694 | 207437 | 12313 | 141 | 1172 | 87 |
| thinking | B | S1 | 120 | 19694 | 207437 | 12313 | 141 | 1172 | 87 |
| thinking | B | B | 120 | 22021 | 269572 | 13257 | 177 | 2009 | 92 |
| thinking | B_oracle | BO | 120 | 22813 | 317506 | 13560 | 176.5 | 2309 | 90.25 |

## Time by stage

Test seconds are measured but not charged; every other stage is charged.

| configuration | condition | prefill total s | decode total s | annotation total s | transpile total s | compile total s | test total s | prefill mean s per attempt | decode mean s per attempt | annotation mean s per attempt | transpile mean s per attempt | compile mean s per attempt | test mean s per attempt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 5.553 | 169.4 | 0 | 0 | 84.23 | 5.381 | 0.04627 | 1.412 | 0 | 0 | 0.7019 | 0.04484 |
| baseline | A | 5.549 | 118.3 | 47.79 | 13.99 | 33.91 | 1.039 | 0.04624 | 0.9856 | 0.3982 | 0.1166 | 0.2825 | 0.008655 |
| baseline | B | 11.4 | 220.5 | 47.79 | 0 | 102.9 | 2.815 | 0.095 | 1.838 | 0.3982 | 0 | 0.8575 | 0.02345 |
| baseline | A_oracle | 0 | 0 | 47.9 | 13.99 | 28.14 | 0.3111 | 0 | 0 | 0.3991 | 0.1166 | 0.2345 | 0.002592 |
| baseline | B_oracle | 6.05 | 437.5 | 47.9 | 0 | 98.75 | 1.461 | 0.05041 | 3.646 | 0.3991 | 0 | 0.823 | 0.01217 |
| few-shot | C0 | 18.8 | 98.74 | 0 | 0 | 72.07 | 22.43 | 0.1566 | 0.8229 | 0 | 0 | 0.6006 | 0.1869 |
| few-shot | A | 18 | 70.66 | 47.36 | 13.99 | 33.11 | 1.296 | 0.15 | 0.5889 | 0.3946 | 0.1166 | 0.2759 | 0.0108 |
| few-shot | B | 38.42 | 167.5 | 47.36 | 0 | 76.88 | 3.025 | 0.3201 | 1.396 | 0.3946 | 0 | 0.6407 | 0.02521 |
| few-shot | A_oracle | 0 | 0 | 47.9 | 13.99 | 28.14 | 0.3111 | 0 | 0 | 0.3991 | 0.1166 | 0.2345 | 0.002592 |
| few-shot | B_oracle | 20.71 | 101.4 | 47.9 | 0 | 86.58 | 2.152 | 0.1726 | 0.8452 | 0.3991 | 0 | 0.7215 | 0.01793 |
| thinking | C0 | 5.43 | 3087 | 0 | 0 | 86.22 | 7.701 | 0.04525 | 25.72 | 0 | 0 | 0.7185 | 0.06417 |
| thinking | A | 5.413 | 1962 | 47 | 13.99 | 30.37 | 0.9793 | 0.04511 | 16.35 | 0.3917 | 0.1166 | 0.2531 | 0.00816 |
| thinking | B | 11.22 | 4484 | 47 | 0 | 98.99 | 3.885 | 0.09353 | 37.37 | 0.3917 | 0 | 0.8249 | 0.03238 |
| thinking | A_oracle | 0 | 0 | 47.9 | 13.99 | 28.14 | 0.3111 | 0 | 0 | 0.3991 | 0.1166 | 0.2345 | 0.002592 |
| thinking | B_oracle | 5.988 | 2986 | 47.9 | 0 | 108.3 | 2.582 | 0.0499 | 24.89 | 0.3991 | 0 | 0.9023 | 0.02151 |

## Tasks never solved (any condition, configuration or run)

For hand inspection (§4.1). Known issues come from harness_validation.csv and reference_check.csv when they exist.

| task | source | attempts | failure steps | known issues |
|---|---|---|---|---|
| HumanEval_92_any_int | humaneval | 30 | compile_error, failed_test | asserts contradict each other, HumanEval-X solution rejected |
| mbpp_640_remove_parenthesis | mbpp | 30 | compile_error, failed_test | no |
| mbpp_783_rgb_to_hsv | mbpp | 30 | compile_error, failed_test | reference fails its Python tests |

## Stage-1 pass rate

Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure.

| configuration | stage-1 attempts | Python ran | Python passed | pass rate | pass rate, per run | pass rate, range |
|---|---|---|---|---|---|---|
| baseline | 120 | 120 | 89 | 0.7417 | 0.75; 0.7333 | 0.7333 to 0.75 |
| few-shot | 120 | 120 | 88 | 0.7333 | 0.7333; 0.7333 | 0.7333 to 0.7333 |
| thinking | 120 | 120 | 98 | 0.8167 | 0.8167; 0.8167 | 0.8167 to 0.8167 |

## Support rate

Share of py2many runs that produced C++, for the reference and for stage-1 inputs.

| input | configuration | transpiles | ok | support rate | rejections by reason |
|---|---|---|---|---|---|
| S1 | baseline | 120 | 85 | 0.7083 | failed: 35 |
| S1 | few-shot | 120 | 78 | 0.65 | failed: 42 |
| S1 | thinking | 120 | 70 | 0.5833 | failed: 50 |
| reference | - | 120 | 80 | 0.6667 | failed: 40 |

## Annotation status

RightTyper outcome on the reference and on stage-1 inputs; missing > 0 counts inputs that still lack an annotation.

| input | configuration | annotations | annotated | unannotated | missing > 0 | unannotated by reason |
|---|---|---|---|---|---|---|
| S1 | baseline | 120 | 120 | 0 | 0 |  |
| S1 | few-shot | 120 | 120 | 0 | 0 |  |
| S1 | thinking | 120 | 120 | 0 | 0 |  |
| reference | - | 120 | 120 | 0 | 0 |  |

## Adapter diagnostic

C++ that failed to compile: how much compiled on its own.

| condition | configuration | compile errors | standalone compiles, adapted TU fails | standalone also fails | not diagnosed |
|---|---|---|---|---|---|
| A | baseline | 67 | 0 | 67 | 0 |
| A | few-shot | 57 | 0 | 57 | 0 |
| A | thinking | 50 | 0 | 50 | 0 |
| A_oracle | - | 64 | 0 | 64 | 0 |
| B | baseline | 61 | 0 | 0 | 61 |
| B | few-shot | 57 | 0 | 0 | 57 |
| B | thinking | 27 | 0 | 0 | 27 |
| B_oracle | baseline | 68 | 0 | 0 | 68 |
| B_oracle | few-shot | 57 | 0 | 0 | 57 |
| B_oracle | thinking | 39 | 0 | 0 | 39 |
| C0 | baseline | 5 | 0 | 0 | 5 |
| C0 | few-shot | 59 | 0 | 0 | 59 |
| C0 | thinking | 3 | 0 | 0 | 3 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | True | 11 | 2107 |
| baseline | A | True | False | 78 | 22741 |
| baseline | A | False | False | 31 | 9257 |
| baseline | B | True | True | 41 | 21275 |
| baseline | B | True | False | 48 | 27927 |
| baseline | B | False | True | 1 | 587 |
| baseline | B | False | False | 30 | 18779 |
| few-shot | A | True | True | 12 | 7834 |
| few-shot | A | True | False | 76 | 53660 |
| few-shot | A | False | False | 32 | 23082 |
| few-shot | B | True | True | 43 | 64985 |
| few-shot | B | True | False | 45 | 68128 |
| few-shot | B | False | True | 2 | 3164 |
| few-shot | B | False | False | 30 | 47914 |
| thinking | A | True | True | 14 | 19120 |
| thinking | A | True | False | 84 | 144101 |
| thinking | A | False | False | 22 | 76223 |
| thinking | B | True | True | 71 | 289517 |
| thinking | B | True | False | 27 | 114925 |
| thinking | B | False | False | 22 | 139852 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 31 | 0.03226 |
| few-shot | 32 | 0.0625 |
| thinking | 22 | 0 |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 0.7105 | 0.7895 | -0.07895 | -0.2632 | 0.05263 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 710.3 | 492.7 | 217.6 | 71.6 | 559.7 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 355 | 207.3 | 147.7 | 69.61 | 334.2 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 3.138 | 1.841 | 1.297 | 0.6034 | 2.966 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 504 | 389 | 115.1 | 63.89 | 189.8 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 251.9 | 163.7 | 88.26 | 53.74 | 134.5 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 2.226 | 1.453 | 0.7732 | 0.4687 | 1.187 | 19 | 14/13 | 15/15 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6829 | 0.7195 | -0.03659 | -0.1341 | 0.04909 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 376.8 | 327.6 | 49.2 | 0.2133 | 112.9 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 184 | 130.8 | 53.29 | 27.35 | 91.27 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.617 | 1.163 | 0.4534 | 0.2275 | 0.7883 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 257 | 235.7 | 21.33 | 10.9 | 32.33 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 125.5 | 94.05 | 31.45 | 21.8 | 41.63 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.102 | 0.8367 | 0.2657 | 0.1828 | 0.3532 | 41 | 29/27 | 30/29 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.6917 | 0.7417 | -0.05 | -0.1333 | 0.025 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 485.3 | 383.3 | 102.1 | 42.67 | 194.8 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 239.7 | 156.5 | 83.11 | 50.52 | 134 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.111 | 1.391 | 0.7199 | 0.4333 | 1.171 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 335.2 | 284.2 | 51.01 | 29.58 | 77.64 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 165.5 | 116.1 | 49.44 | 34.58 | 66.31 | 60 | 43/40 | 45/44 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.458 | 1.032 | 0.4264 | 0.2951 | 0.5769 | 60 | 43/40 | 45/44 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 0.3684 | 0.8421 | -0.4737 | -0.6053 | -0.3421 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 8439 | 902.9 | 7536 | 195.3 | 8041 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 890.4 | 79.59 | 810.8 | 48.22 | 946.1 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 9.444 | 0.8761 | 8.568 | 0.4488 | 9.84 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 840.7 | 760.3 | 80.37 | 51.47 | 119 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 92.61 | 67.03 | 25.58 | 13.29 | 39.87 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 0.9736 | 0.7377 | 0.2358 | 0.1264 | 0.3623 | 19 | 1/13 | 16/16 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | 0.3902 | 0.6829 | -0.2927 | -0.4268 | -0.1585 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | 2681 | 994.3 | 1686 | 742.4 | 4592 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | 353.8 | 101.7 | 252.1 | 120.9 | 702.7 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | 3.592 | 1.083 | 2.51 | 1.203 | 6.996 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | 724.4 | 679.1 | 45.3 | 35.02 | 56.28 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | 96.88 | 69.45 | 27.43 | 17.9 | 37.88 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | 0.9822 | 0.7394 | 0.2428 | 0.1599 | 0.3335 | 41 | 7/25 | 28/28 | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 0.3833 | 0.7333 | -0.35 | -0.4583 | -0.2417 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 3405 | 961.1 | 2444 | 1278 | 7131 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 418.6 | 93.66 | 324.9 | 166.9 | 916.3 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 4.305 | 1.008 | 3.298 | 1.695 | 9.342 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 761.2 | 704.8 | 56.41 | 43.55 | 71.38 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 95.53 | 68.68 | 26.84 | 19.15 | 35.32 | 60 | 8/38 | 44/44 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 0.9795 | 0.7389 | 0.2406 | 0.1734 | 0.3146 | 60 | 8/38 | 44/44 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.7105 | 0.8947 | -0.1842 | -0.3158 | -0.07895 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 6214 | 2791 | 3423 | 1501 | 6849 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 5852 | 2544 | 3309 | 1421 | 6655 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 54.85 | 23.15 | 31.71 | 13.03 | 64.67 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 4226 | 2497 | 1729 | 622.1 | 3155 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3978 | 2276 | 1702 | 596.3 | 3126 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 37.27 | 20.71 | 16.56 | 5.466 | 30.95 | 19 | 16/11 | 17/17 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7561 | 0.7805 | -0.02439 | -0.07317 | 0 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3181 | 2259 | 922.6 | 415.9 | 1622 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3013 | 2082 | 930.3 | 428.5 | 1626 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 27.03 | 18.44 | 8.592 | 3.794 | 15.32 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2405 | 1763 | 642.5 | 299.1 | 1087 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2278 | 1625 | 652.6 | 309.1 | 1097 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 20.44 | 14.39 | 6.047 | 2.752 | 10.4 | 41 | 31/31 | 32/32 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7417 | 0.8167 | -0.075 | -0.1333 | -0.025 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 4041 | 2443 | 1598 | 921.2 | 2471 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3817 | 2242 | 1574 | 905.6 | 2446 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 34.92 | 20.07 | 14.85 | 8.336 | 23.42 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 2982 | 1995 | 986.5 | 553.4 | 1529 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2816 | 1831 | 985 | 549.1 | 1531 | 60 | 47/42 | 49/49 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 25.77 | 16.39 | 9.376 | 5.066 | 14.86 | 60 | 47/42 | 49/49 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0 | 0.7105 | -0.7105 | -0.8947 | -0.5 | 19 | 0/0 | 14/13 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | nan | 710.3 | nan | nan | nan | 19 | 0/0 | 14/13 | 2000 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | nan | 355 | nan | nan | nan | 19 | 0/0 | 14/13 | 2000 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | nan | 4.092 | nan | nan | nan | 19 | 0/0 | 14/13 | 2000 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.1341 | 0.6829 | -0.5488 | -0.6951 | -0.4024 | 41 | 6/5 | 29/27 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1771 | 376.8 | 1395 | 604.1 | 4644 | 41 | 6/5 | 29/27 | 2 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 707 | 184 | 522.9 | 206.5 | 1941 | 41 | 6/5 | 29/27 | 2 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 12.43 | 2.662 | 9.767 | 4.406 | 32.7 | 41 | 6/5 | 29/27 | 2 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.09167 | 0.6917 | -0.6 | -0.7167 | -0.475 | 60 | 6/5 | 43/40 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 3126 | 485.3 | 2641 | 1172 | 1.094e+04 | 60 | 6/5 | 43/40 | 3 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 1277 | 239.7 | 1037 | 431.8 | 4572 | 60 | 6/5 | 43/40 | 3 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 20.12 | 3.127 | 17 | 7.777 | 71.34 | 60 | 6/5 | 43/40 | 3 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.2105 | 0.7105 | -0.5 | -0.7105 | -0.2895 | 19 | 4/4 | 14/13 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 3175 | 710.3 | 2464 | 1054 | 1.14e+04 | 19 | 4/4 | 14/13 | 8 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 1255 | 355 | 900 | 337.8 | 4290 | 19 | 4/4 | 14/13 | 8 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 15.93 | 4.092 | 11.84 | 4.901 | 55.74 | 19 | 4/4 | 14/13 | 8 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.4146 | 0.6829 | -0.2683 | -0.4146 | -0.122 | 41 | 17/17 | 29/27 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 1270 | 376.8 | 892.9 | 583.8 | 1513 | 41 | 17/17 | 29/27 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 468.6 | 184 | 284.5 | 170.7 | 509.4 | 41 | 17/17 | 29/27 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 7.504 | 2.662 | 4.842 | 2.864 | 8.734 | 41 | 17/17 | 29/27 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.35 | 0.6917 | -0.3417 | -0.4667 | -0.2167 | 60 | 21/21 | 43/40 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 1633 | 485.3 | 1147 | 751.9 | 1943 | 60 | 21/21 | 43/40 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 618.4 | 239.7 | 378.7 | 227.9 | 688.4 | 60 | 21/21 | 43/40 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 9.11 | 3.127 | 5.983 | 3.66 | 10.68 | 60 | 21/21 | 43/40 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0 | 0.2368 | -0.2368 | -0.4474 | -0.07895 | 19 | 0/0 | 5/4 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 1152 | nan | nan | nan | 19 | 0/0 | 5/4 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 388.6 | nan | nan | nan | 19 | 0/0 | 5/4 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | 7.728 | nan | nan | nan | 19 | 0/0 | 5/4 | 2000 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1951 | 0.439 | -0.2439 | -0.378 | -0.122 | 41 | 8/8 | 17/19 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1611 | -1611 | -4258 | -526.7 | 41 | 8/8 | 17/19 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1151 | -1151 | -3686 | -174.5 | 41 | 8/8 | 17/19 | 1 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.937 | 14.53 | -10.59 | -36.28 | 0.7501 | 41 | 8/8 | 17/19 | 1 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1333 | 0.375 | -0.2417 | -0.35 | -0.1417 | 60 | 8/8 | 22/23 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 1513 | -1513 | -3545 | -609.2 | 60 | 8/8 | 22/23 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 994.8 | -994.8 | -2917 | -201.8 | 60 | 8/8 | 22/23 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 5.627 | 13.12 | -7.494 | -26.45 | 4.085 | 60 | 8/8 | 22/23 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.05263 | 0.3684 | -0.3158 | -0.4211 | -0.2105 | 19 | 1/1 | 1/13 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 1.445e+04 | 8439 | 6008 | 1105 | 6189 | 19 | 1/1 | 1/13 | 713 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 1274 | 890.4 | 383.1 | 36.89 | 554.7 | 19 | 1/1 | 1/13 | 713 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 28.42 | 14.97 | 13.45 | 2.949 | 16.12 | 19 | 1/1 | 1/13 | 713 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.122 | 0.3902 | -0.2683 | -0.378 | -0.1585 | 41 | 5/5 | 7/25 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 5568 | 2681 | 2888 | 482.4 | 1.167e+04 | 41 | 5/5 | 7/25 | 16 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 569.5 | 353.8 | 215.7 | -38.15 | 1183 | 41 | 5/5 | 7/25 | 16 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 12.63 | 5.715 | 6.914 | 1.716 | 26.57 | 41 | 5/5 | 7/25 | 16 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1 | 0.3833 | -0.2833 | -0.3667 | -0.2 | 60 | 6/6 | 8/38 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 7048 | 3405 | 3643 | 889.9 | 1.676e+04 | 60 | 6/6 | 8/38 | 3 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 686.8 | 418.6 | 268.2 | -13.32 | 1493 | 60 | 6/6 | 8/38 | 3 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 15.26 | 6.843 | 8.417 | 2.562 | 36.08 | 60 | 6/6 | 8/38 | 3 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.3421 | 0.3684 | -0.02632 | -0.1053 | 0.05263 | 19 | 2/11 | 1/13 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 8803 | 8439 | 364.4 | -2782 | 1.542e+04 | 19 | 2/11 | 1/13 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 865.8 | 890.4 | -24.6 | -330.1 | 1622 | 19 | 2/11 | 1/13 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 14.63 | 14.97 | -0.3325 | -5.454 | 25.87 | 19 | 2/11 | 1/13 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.3902 | 0.3902 | 0 | -0.08537 | 0.07317 | 41 | 5/27 | 7/25 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 7308 | 2681 | 4627 | 2346 | 2.44e+04 | 41 | 5/27 | 7/25 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 786.4 | 353.8 | 432.5 | 187.2 | 2506 | 41 | 5/27 | 7/25 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 13.01 | 5.715 | 7.299 | 3.455 | 41.63 | 41 | 5/27 | 7/25 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.375 | 0.3833 | -0.008333 | -0.06667 | 0.05 | 60 | 7/38 | 8/38 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 7736 | 3405 | 4331 | 2084 | 1.237e+04 | 60 | 7/38 | 8/38 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 809.1 | 418.6 | 390.5 | 148.4 | 1214 | 60 | 7/38 | 8/38 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 13.48 | 6.843 | 6.634 | 2.68 | 20.11 | 60 | 7/38 | 8/38 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0 | 0.3684 | -0.3684 | -0.5 | -0.2368 | 19 | 0/0 | 2/12 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 4488 | nan | nan | nan | 19 | 0/0 | 2/12 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 487.8 | nan | nan | nan | 19 | 0/0 | 2/12 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 10.48 | nan | nan | nan | 19 | 0/0 | 2/12 | 2000 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1951 | 0.4756 | -0.2805 | -0.3659 | -0.1829 | 41 | 8/8 | 10/29 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 2338 | -2338 | -4240 | -1648 | 41 | 8/8 | 10/29 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 277.5 | -277.5 | -551.6 | -176.1 | 41 | 8/8 | 10/29 | 1 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.937 | 5.81 | -1.873 | -3.949 | 0.07561 | 41 | 8/8 | 10/29 | 1 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1333 | 0.4417 | -0.3083 | -0.3833 | -0.2333 | 60 | 8/8 | 12/41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 2702 | -2702 | -4838 | -1914 | 60 | 8/8 | 12/41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 312.6 | -312.6 | -574.2 | -206.9 | 60 | 8/8 | 12/41 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 5.627 | 6.57 | -0.9429 | -3.272 | 4.209 | 60 | 8/8 | 12/41 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.05263 | 0.7105 | -0.6579 | -0.8421 | -0.4474 | 19 | 1/1 | 16/11 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 4.745e+04 | 6214 | 4.124e+04 | 2434 | 5.89e+04 | 19 | 1/1 | 16/11 | 713 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 4.324e+04 | 5852 | 3.739e+04 | 1459 | 5.486e+04 | 19 | 1/1 | 16/11 | 713 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 407.6 | 55.87 | 351.7 | 10.73 | 526.1 | 19 | 1/1 | 16/11 | 713 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1463 | 0.7561 | -0.6098 | -0.7561 | -0.4634 | 41 | 6/6 | 31/31 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 1.205e+04 | 3181 | 8864 | 3376 | 3.321e+04 | 41 | 6/6 | 31/31 | 3 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.111e+04 | 3013 | 8093 | 3036 | 3.052e+04 | 41 | 6/6 | 31/31 | 3 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 103.6 | 27.99 | 75.61 | 28.49 | 285 | 41 | 6/6 | 31/31 | 3 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1167 | 0.7417 | -0.625 | -0.75 | -0.5081 | 60 | 7/7 | 47/42 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.71e+04 | 4041 | 1.306e+04 | 5118 | 4.439e+04 | 60 | 7/7 | 47/42 | 2 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.57e+04 | 3817 | 1.188e+04 | 4532 | 4.117e+04 | 60 | 7/7 | 47/42 | 2 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 147 | 35.89 | 111.1 | 42.11 | 387.8 | 60 | 7/7 | 47/42 | 2 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.6053 | 0.7105 | -0.1053 | -0.3158 | 0.07895 | 19 | 10/13 | 16/11 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 8871 | 6214 | 2657 | -1569 | 7847 | 19 | 10/13 | 16/11 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 8208 | 5852 | 2355 | -1699 | 7213 | 19 | 10/13 | 16/11 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 76.2 | 55.87 | 20.33 | -19.47 | 66.76 | 19 | 10/13 | 16/11 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.5854 | 0.7561 | -0.1707 | -0.2927 | -0.06098 | 41 | 25/23 | 31/31 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 7112 | 3181 | 3931 | 2664 | 5926 | 41 | 25/23 | 31/31 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 6555 | 3013 | 3543 | 2358 | 5395 | 41 | 25/23 | 31/31 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 60.33 | 27.99 | 32.34 | 21.44 | 49.37 | 41 | 25/23 | 31/31 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.5917 | 0.7417 | -0.15 | -0.25 | -0.05833 | 60 | 35/36 | 47/42 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 7664 | 4041 | 3624 | 2336 | 5390 | 60 | 35/36 | 47/42 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 7077 | 3817 | 3260 | 2037 | 4912 | 60 | 35/36 | 47/42 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 65.35 | 35.89 | 29.46 | 17.94 | 44.86 | 60 | 35/36 | 47/42 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0 | 0.4211 | -0.4211 | -0.6316 | -0.2105 | 19 | 0/0 | 9/7 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 7589 | nan | nan | nan | 19 | 0/0 | 9/7 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 7168 | nan | nan | nan | 19 | 0/0 | 9/7 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | 67.19 | nan | nan | nan | 19 | 0/0 | 9/7 | 2000 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1951 | 0.6585 | -0.4634 | -0.6098 | -0.3171 | 41 | 8/8 | 26/28 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4349 | -4349 | -5805 | -3351 | 41 | 8/8 | 26/28 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4049 | -4049 | -5413 | -3091 | 41 | 8/8 | 26/28 | 1 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.937 | 38.8 | -34.86 | -47.17 | -25.47 | 41 | 8/8 | 26/28 | 1 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1333 | 0.5833 | -0.45 | -0.5669 | -0.3417 | 60 | 8/8 | 35/35 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 5055 | -5055 | -6499 | -4041 | 60 | 8/8 | 35/35 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4730 | -4730 | -6098 | -3756 | 60 | 8/8 | 35/35 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 5.627 | 44.98 | -39.35 | -50.38 | -29.2 | 60 | 8/8 | 35/35 | 0 |

## RQ3: thinking and few-shot against baseline

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.3684 | 0.7105 | -0.3421 | -0.527 | -0.1579 | 19 | 1/13 | 14/13 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 8439 | 710.3 | 7729 | 255.1 | 8073 | 19 | 1/13 | 14/13 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 890.4 | 355 | 535.4 | -375.6 | 617.8 | 19 | 1/13 | 14/13 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 14.97 | 4.092 | 10.87 | -3.224 | 11.76 | 19 | 1/13 | 14/13 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.3902 | 0.6829 | -0.2927 | -0.3902 | -0.2073 | 41 | 7/25 | 29/27 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 2681 | 376.8 | 2304 | 1421 | 5195 | 41 | 7/25 | 29/27 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 353.8 | 184 | 169.8 | 55.26 | 588.9 | 41 | 7/25 | 29/27 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 5.715 | 2.662 | 3.053 | 1.3 | 9.277 | 41 | 7/25 | 29/27 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.3833 | 0.6917 | -0.3083 | -0.4 | -0.2167 | 60 | 8/38 | 43/40 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 3405 | 485.3 | 2920 | 1770 | 7603 | 60 | 8/38 | 43/40 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 418.6 | 239.7 | 178.9 | 32.55 | 755.9 | 60 | 8/38 | 43/40 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 6.843 | 3.127 | 3.716 | 1.482 | 12.9 | 60 | 8/38 | 43/40 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.7105 | 0.7105 | 0 | -0.2105 | 0.2105 | 19 | 16/11 | 14/13 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 6214 | 710.3 | 5504 | 3166 | 9346 | 19 | 16/11 | 14/13 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 5852 | 355 | 5497 | 3157 | 9270 | 19 | 16/11 | 14/13 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 55.87 | 4.092 | 51.77 | 28.78 | 89.2 | 19 | 16/11 | 14/13 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7561 | 0.6829 | 0.07317 | 0.0122 | 0.1585 | 41 | 31/31 | 29/27 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3181 | 376.8 | 2804 | 1964 | 3930 | 41 | 31/31 | 29/27 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3013 | 184 | 2829 | 1980 | 3964 | 41 | 31/31 | 29/27 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 27.99 | 2.662 | 25.33 | 17.45 | 35.88 | 41 | 31/31 | 29/27 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7417 | 0.6917 | 0.05 | -0.025 | 0.1333 | 60 | 47/42 | 43/40 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 4041 | 485.3 | 3556 | 2584 | 4739 | 60 | 47/42 | 43/40 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3817 | 239.7 | 3577 | 2607 | 4761 | 60 | 47/42 | 43/40 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 35.89 | 3.127 | 32.77 | 23.43 | 44.06 | 60 | 47/42 | 43/40 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1/1 | 0/0 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 1.445e+04 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 1274 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 28.42 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.122 | 0.1341 | -0.0122 | -0.08537 | 0.06098 | 41 | 5/5 | 6/5 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 5568 | 1771 | 3797 | 1591 | 1.223e+04 | 41 | 5/5 | 6/5 | 16 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 569.5 | 707 | -137.5 | -1012 | 572.8 | 41 | 5/5 | 6/5 | 16 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 12.63 | 12.43 | 0.1992 | -12.74 | 16.5 | 41 | 5/5 | 6/5 | 16 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.1 | 0.09167 | 0.008333 | -0.05 | 0.06667 | 60 | 6/6 | 6/5 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 7048 | 3126 | 3922 | -52.3 | 1.629e+04 | 60 | 6/6 | 6/5 | 5 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 686.8 | 1277 | -590.2 | -3142 | 139.7 | 60 | 6/6 | 6/5 | 5 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 15.26 | 20.12 | -4.863 | -39.72 | 13.79 | 60 | 6/6 | 6/5 | 5 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.05263 | 0 | 0.05263 | 0 | 0.1579 | 19 | 1/1 | 0/0 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 4.745e+04 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 4.324e+04 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 407.6 | nan | nan | nan | nan | 19 | 1/1 | 0/0 | 2000 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.1463 | 0.1341 | 0.0122 | -0.06098 | 0.08537 | 41 | 6/6 | 6/5 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 1.205e+04 | 1771 | 1.027e+04 | 5262 | 3.176e+04 | 41 | 6/6 | 6/5 | 3 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 1.111e+04 | 707 | 1.04e+04 | 5505 | 3.237e+04 | 41 | 6/6 | 6/5 | 3 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 103.6 | 12.43 | 91.17 | 47.15 | 281.8 | 41 | 6/6 | 6/5 | 3 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.1167 | 0.09167 | 0.025 | -0.03333 | 0.09167 | 60 | 7/7 | 6/5 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 1.71e+04 | 3126 | 1.398e+04 | 6772 | 3.99e+04 | 60 | 7/7 | 6/5 | 4 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 1.57e+04 | 1277 | 1.442e+04 | 7479 | 4.178e+04 | 60 | 7/7 | 6/5 | 4 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 147 | 20.12 | 126.9 | 63.06 | 364.1 | 60 | 7/7 | 6/5 | 4 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.3421 | 0.2105 | 0.1316 | -0.05263 | 0.3158 | 19 | 2/11 | 4/4 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 8803 | 3175 | 5628 | -5419 | 1.396e+04 | 19 | 2/11 | 4/4 | 8 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 865.8 | 1255 | -389.2 | -3730 | 694.1 | 19 | 2/11 | 4/4 | 8 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 14.63 | 15.93 | -1.3 | -41.61 | 15.33 | 19 | 2/11 | 4/4 | 8 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.3902 | 0.4146 | -0.02439 | -0.1463 | 0.09756 | 41 | 5/27 | 17/17 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 7308 | 1270 | 6038 | 3175 | 3.002e+04 | 41 | 5/27 | 17/17 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 786.4 | 468.6 | 317.8 | 21.95 | 2697 | 41 | 5/27 | 17/17 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 13.01 | 7.504 | 5.51 | 0.5583 | 44.4 | 41 | 5/27 | 17/17 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.375 | 0.35 | 0.025 | -0.08333 | 0.1333 | 60 | 7/38 | 21/21 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 7736 | 1633 | 6103 | 3446 | 1.502e+04 | 60 | 7/38 | 21/21 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 809.1 | 618.4 | 190.7 | -124.9 | 1208 | 60 | 7/38 | 21/21 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 13.48 | 9.11 | 4.368 | -0.6857 | 20.35 | 60 | 7/38 | 21/21 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.6053 | 0.2105 | 0.3947 | 0.2105 | 0.6053 | 19 | 10/13 | 4/4 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 8871 | 3175 | 5697 | -2066 | 1.086e+04 | 19 | 10/13 | 4/4 | 8 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 8208 | 1255 | 6953 | 3229 | 1.239e+04 | 19 | 10/13 | 4/4 | 8 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 76.2 | 15.93 | 60.27 | 17.83 | 111.9 | 19 | 10/13 | 4/4 | 8 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.5854 | 0.4146 | 0.1707 | 0.03659 | 0.3171 | 41 | 25/23 | 17/17 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 7112 | 1270 | 5843 | 4281 | 8206 | 41 | 25/23 | 17/17 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 6555 | 468.6 | 6087 | 4516 | 8479 | 41 | 25/23 | 17/17 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 60.33 | 7.504 | 52.82 | 38.5 | 74.4 | 41 | 25/23 | 17/17 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.5917 | 0.35 | 0.2417 | 0.125 | 0.3583 | 60 | 35/36 | 21/21 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 7664 | 1633 | 6032 | 4478 | 8084 | 60 | 35/36 | 21/21 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 7077 | 618.4 | 6458 | 4930 | 8590 | 60 | 35/36 | 21/21 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 65.35 | 9.11 | 56.24 | 42.1 | 75.75 | 60 | 35/36 | 21/21 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.3684 | 0.2368 | 0.1316 | -0.05329 | 0.2895 | 19 | 2/12 | 5/4 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 4488 | 1152 | 3336 | -2187 | 7377 | 19 | 2/12 | 5/4 | 7 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 487.8 | 388.6 | 99.26 | -1018 | 564.6 | 19 | 2/12 | 5/4 | 7 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 10.48 | 7.728 | 2.748 | -19.53 | 12.74 | 19 | 2/12 | 5/4 | 7 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.4756 | 0.439 | 0.03659 | -0.07317 | 0.1463 | 41 | 10/29 | 17/19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 2338 | 1611 | 727.7 | -1531 | 2788 | 41 | 10/29 | 17/19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 277.5 | 1151 | -873.1 | -3357 | 136.3 | 41 | 10/29 | 17/19 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 5.81 | 14.53 | -8.719 | -34.02 | 2.492 | 41 | 10/29 | 17/19 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.4417 | 0.375 | 0.06667 | -0.03333 | 0.1502 | 60 | 12/41 | 22/23 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 2702 | 1513 | 1190 | -564.6 | 3322 | 60 | 12/41 | 22/23 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 312.6 | 994.8 | -682.3 | -2535 | 162.9 | 60 | 12/41 | 22/23 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 6.57 | 13.12 | -6.551 | -25.75 | 3.036 | 60 | 12/41 | 22/23 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.4211 | 0.2368 | 0.1842 | 0 | 0.3947 | 19 | 9/7 | 5/4 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 7589 | 1152 | 6438 | 2977 | 1.314e+04 | 19 | 9/7 | 5/4 | 7 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 7168 | 388.6 | 6780 | 4267 | 1.352e+04 | 19 | 9/7 | 5/4 | 7 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 67.19 | 7.728 | 59.46 | 32.22 | 119 | 19 | 9/7 | 5/4 | 7 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6585 | 0.439 | 0.2195 | 0.08537 | 0.3537 | 41 | 26/28 | 17/19 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4349 | 1611 | 2739 | 303.3 | 4564 | 41 | 26/28 | 17/19 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 4049 | 1151 | 2899 | 518.4 | 4733 | 41 | 26/28 | 17/19 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 38.8 | 14.53 | 24.27 | -0.4724 | 42.03 | 41 | 26/28 | 17/19 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.5833 | 0.375 | 0.2083 | 0.1083 | 0.3167 | 60 | 35/35 | 22/23 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 5055 | 1513 | 3543 | 1570 | 5208 | 60 | 35/35 | 22/23 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 4730 | 994.8 | 3735 | 1829 | 5406 | 60 | 35/35 | 22/23 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 44.98 | 13.12 | 31.86 | 12.13 | 48.25 | 60 | 35/35 | 22/23 | 0 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0.1333 |  | 0 |  |  | 60 | 8/8 |  |  |

## A_oracle determinism across runs

Annotated code, py2many output and outcome should not vary.

| field | tasks compared (two or more runs) | tasks that differ | differing tasks |
|---|---|---|---|
| annotated code | 60 | 0 |  |
| py2many output | 60 | 0 |  |
| outcome | 60 | 0 |  |

## Simulated lower generation caps

Calls longer than the cap are cut there and fail; cost is recharged at the call's own decode rate.

| cap | configuration | condition | pass@1 | solved per run | tokens per correct (total) | tokens per correct (generated) | seconds per correct | truncation rate |
|---|---|---|---|---|---|---|---|---|
| 2048 | baseline | C0 | 0.6917 | 43/40 | 485.3 | 239.7 | 3.127 | 0 |
| 2048 | baseline | A | 0.09167 | 6/5 | 3126 | 1277 | 20.12 | 0 |
| 2048 | baseline | B | 0.35 | 21/21 | 1633 | 618.4 | 9.11 | 0 |
| 2048 | baseline | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 2048 | baseline | B_oracle | 0.375 | 22/23 | 875.2 | 357.4 | 6.589 | 0.01667 |
| 2048 | few-shot | C0 | 0.3833 | 8/38 | 3405 | 418.6 | 6.843 | 0 |
| 2048 | few-shot | A | 0.1 | 6/6 | 7048 | 686.8 | 15.26 | 0 |
| 2048 | few-shot | B | 0.375 | 7/38 | 7736 | 809.1 | 13.48 | 0 |
| 2048 | few-shot | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 2048 | few-shot | B_oracle | 0.4417 | 12/41 | 2702 | 312.6 | 6.57 | 0 |
| 2048 | thinking | C0 | 0.45 | 30/24 | 4057 | 3684 | 33.77 | 0.4667 |
| 2048 | thinking | A | 0.09167 | 5/6 | 1.676e+04 | 1.495e+04 | 138.1 | 0.275 |
| 2048 | thinking | B | 0.2833 | 15/19 | 9961 | 8939 | 81.16 | 0.3237 |
| 2048 | thinking | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 2048 | thinking | B_oracle | 0.225 | 13/14 | 8091 | 7245 | 68.13 | 0.5417 |
| 4096 | baseline | C0 | 0.6917 | 43/40 | 485.3 | 239.7 | 3.127 | 0 |
| 4096 | baseline | A | 0.09167 | 6/5 | 3126 | 1277 | 20.12 | 0 |
| 4096 | baseline | B | 0.35 | 21/21 | 1633 | 618.4 | 9.11 | 0 |
| 4096 | baseline | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 4096 | baseline | B_oracle | 0.375 | 22/23 | 966.3 | 448.4 | 7.522 | 0.01667 |
| 4096 | few-shot | C0 | 0.3833 | 8/38 | 3405 | 418.6 | 6.843 | 0 |
| 4096 | few-shot | A | 0.1 | 6/6 | 7048 | 686.8 | 15.26 | 0 |
| 4096 | few-shot | B | 0.375 | 7/38 | 7736 | 809.1 | 13.48 | 0 |
| 4096 | few-shot | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 4096 | few-shot | B_oracle | 0.4417 | 12/41 | 2702 | 312.6 | 6.57 | 0 |
| 4096 | thinking | C0 | 0.65 | 42/36 | 3705 | 3449 | 31.95 | 0.175 |
| 4096 | thinking | A | 0.1167 | 7/7 | 1.574e+04 | 1.433e+04 | 133.4 | 0.03333 |
| 4096 | thinking | B | 0.5333 | 31/33 | 7687 | 7048 | 64.65 | 0.07627 |
| 4096 | thinking | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 4096 | thinking | B_oracle | 0.45 | 28/26 | 5726 | 5303 | 50.08 | 0.2083 |
| 8192 | baseline | C0 | 0.6917 | 43/40 | 485.3 | 239.7 | 3.127 | 0 |
| 8192 | baseline | A | 0.09167 | 6/5 | 3126 | 1277 | 20.12 | 0 |
| 8192 | baseline | B | 0.35 | 21/21 | 1633 | 618.4 | 9.11 | 0 |
| 8192 | baseline | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 8192 | baseline | B_oracle | 0.375 | 22/23 | 1148 | 630.6 | 9.389 | 0.01667 |
| 8192 | few-shot | C0 | 0.3833 | 8/38 | 3405 | 418.6 | 6.843 | 0 |
| 8192 | few-shot | A | 0.1 | 6/6 | 7048 | 686.8 | 15.26 | 0 |
| 8192 | few-shot | B | 0.375 | 7/38 | 7736 | 809.1 | 13.48 | 0 |
| 8192 | few-shot | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 8192 | few-shot | B_oracle | 0.4417 | 12/41 | 2702 | 312.6 | 6.57 | 0 |
| 8192 | thinking | C0 | 0.7 | 45/39 | 4001 | 3763 | 35.15 | 0.05833 |
| 8192 | thinking | A | 0.1167 | 7/7 | 1.663e+04 | 1.522e+04 | 142.2 | 0.01667 |
| 8192 | thinking | B | 0.5917 | 35/36 | 7491 | 6908 | 63.71 | 0.01261 |
| 8192 | thinking | A_oracle | 0.1333 | 8/8 | 0 | 0 | 5.627 | 0 |
| 8192 | thinking | B_oracle | 0.5667 | 33/35 | 5120 | 4784 | 45.45 | 0.025 |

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
