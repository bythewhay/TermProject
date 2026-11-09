# Analysis summary

Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3. Runs: 1, 2, 3. 512 tasks, 23040 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 152 | 113/110/115 | 0.7412 | 0.7434; 0.7237; 0.7566 | 0.7237 to 0.7566 | 715.6 | 711.9; 735.3; 699.7 | 699.7 to 735.3 | 354.4 | 351.8; 365.5; 345.9 | 345.9 to 365.5 | 4.079 | 4.052; 4.196; 3.987 | 3.987 to 4.196 | 2.424 | 2.415; 2.443; 2.415 | 2.415 to 2.443 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 360 | 236/242/246 | 0.6704 | 0.6556; 0.6722; 0.6833 | 0.6556 to 0.6833 | 413.4 | 399.9; 456.7; 383.5 | 383.5 to 456.7 | 210.5 | 192.5; 254.5; 184.6 | 184.6 to 254.5 | 2.935 | 2.757; 3.387; 2.662 | 2.662 to 3.387 | 1.375 | 1.224; 1.677; 1.225 | 1.224 to 1.677 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| baseline | C0 | combined | 512 | 349/352/361 | 0.6914 | 0.6816; 0.6875; 0.7051 | 0.6816 to 0.7051 | 509.7 | 500.9; 543.8; 484.2 | 484.2 to 543.8 | 256.4 | 244.1; 289.1; 235.9 | 235.9 to 289.1 | 3.3 | 3.177; 3.64; 3.084 | 3.084 to 3.64 | 1.687 | 1.577; 1.904; 1.578 | 1.577 to 1.904 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |
| baseline | A | humaneval | 152 | 7/7/7 | 0.04605 | 0.04605; 0.04605; 0.04605 | 0.04605 to 0.04605 | 8846 | 8894; 8834; 8809 | 8809 to 8894 | 3735 | 3783; 3723; 3698 | 3698 to 3783 | 48.88 | 49.28; 48.82; 48.54 | 48.54 to 49.28 | 2.984 | 2.999; 2.977; 2.977 | 2.977 to 2.999 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | mbpp | 360 | 34/30/35 | 0.09167 | 0.09444; 0.08333; 0.09722 | 0.08333 to 0.09722 | 2632 | 2543; 2877; 2476 | 2476 to 2877 | 1064 | 1028; 1160; 1004 | 1004 to 1160 | 17.68 | 17.08; 19.31; 16.64 | 16.64 to 19.31 | 2.33 | 2.321; 2.334; 2.335 | 2.321 to 2.335 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | combined | 512 | 41/37/42 | 0.07812 | 0.08008; 0.07227; 0.08203 | 0.07227 to 0.08203 | 3721 | 3627; 4004; 3531 | 3531 to 4004 | 1532 | 1498; 1645; 1453 | 1453 to 1645 | 23.14 | 22.58; 24.89; 21.96 | 21.96 to 24.89 | 2.524 | 2.522; 2.525; 2.526 | 2.522 to 2.526 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | humaneval | 152 | 65/62/59 | 0.4079 | 0.4276; 0.4079; 0.3882 | 0.3882 to 0.4276 | 1788 | 1715; 1785; 1864 | 1715 to 1864 | 729.8 | 707; 727.4; 755.1 | 707 to 755.1 | 9.324 | 8.894; 9.268; 9.811 | 8.894 to 9.811 | 3.625 | 3.661; 3.618; 3.594 | 3.594 to 3.661 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | mbpp | 360 | 113/111/118 | 0.3167 | 0.3139; 0.3083; 0.3278 | 0.3083 to 0.3278 | 1870 | 1697; 2156; 1757 | 1697 to 2156 | 813.3 | 631.1; 1072; 736.7 | 631.1 to 1072 | 11.15 | 9.323; 13.81; 10.32 | 9.323 to 13.81 | 3.345 | 2.736; 4.104; 3.194 | 2.736 to 4.104 | 0.001852 | 0; 0.004167; 0.001389 | 0 to 0.004167 |
| baseline | B | combined | 512 | 178/173/177 | 0.3438 | 0.3477; 0.3379; 0.3457 | 0.3379 to 0.3477 | 1840 | 1704; 2023; 1793 | 1704 to 2023 | 783.4 | 658.8; 948.6; 742.8 | 658.8 to 948.6 | 10.5 | 9.166; 12.18; 10.15 | 9.166 to 12.18 | 3.428 | 3.01; 3.96; 3.313 | 3.01 to 3.96 | 0.001302 | 0; 0.00293; 0.0009766 | 0 to 0.00293 |
| baseline | A_oracle | humaneval | 152 | 11/11/11 | 0.07237 | 0.07237; 0.07237; 0.07237 | 0.07237 to 0.07237 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 10.04 | 10; 10.04; 10.06 | 10 to 10.06 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 360 | 54/54/54 | 0.15 | 0.15; 0.15; 0.15 | 0.15 to 0.15 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.985 | 5.013; 4.968; 4.973 | 4.968 to 5.013 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 512 | 65/65/65 | 0.127 | 0.127; 0.127; 0.127 | 0.127 to 0.127 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 5.839 | 5.857; 5.827; 5.834 | 5.827 to 5.857 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 152 | 70/64/67 | 0.4408 | 0.4605; 0.4211; 0.4408 | 0.4211 to 0.4605 | 722.1 | 691; 755.5; 719.9 | 691 to 755.5 | 281.4 | 269.7; 294.7; 279.7 | 269.7 to 294.7 | 4.828 | 4.628; 5.053; 4.802 | 4.628 to 5.053 | 2.023 | 2.019; 2.04; 2.011 | 2.011 to 2.04 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 360 | 158/158/154 | 0.4352 | 0.4389; 0.4389; 0.4278 | 0.4278 to 0.4389 | 772.4 | 869.3; 764.3; 683.5 | 683.5 to 869.3 | 330.2 | 430.9; 325.9; 233.8 | 233.8 to 430.9 | 6.056 | 7.068; 5.988; 5.111 | 5.111 to 7.068 | 2.282 | 2.74; 2.274; 1.833 | 1.833 to 2.74 | 0.002778 | 0.005556; 0.002778; 0 | 0 to 0.005556 |
| baseline | B_oracle | combined | 512 | 228/222/221 | 0.4368 | 0.4453; 0.4336; 0.4316 | 0.4316 to 0.4453 | 756.9 | 814.5; 761.7; 694.5 | 694.5 to 814.5 | 315.3 | 381.4; 316.9; 247.7 | 247.7 to 381.4 | 5.685 | 6.319; 5.719; 5.018 | 5.018 to 6.319 | 2.205 | 2.526; 2.204; 1.885 | 1.885 to 2.526 | 0.001953 | 0.003906; 0.001953; 0 | 0 to 0.003906 |
| few-shot | C0 | humaneval | 152 | 110/107/109 | 0.7149 | 0.7237; 0.7039; 0.7171 | 0.7039 to 0.7237 | 1953 | 1923; 1986; 1949 | 1923 to 1986 | 190.6 | 182.5; 196.6; 192.7 | 182.5 to 196.6 | 3.075 | 2.987; 3.146; 3.093 | 2.987 to 3.146 | 1.61 | 1.589; 1.613; 1.629 | 1.589 to 1.629 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 360 | 244/239/236 | 0.6657 | 0.6778; 0.6639; 0.6556 | 0.6556 to 0.6778 | 1877 | 1888; 1860; 1884 | 1860 to 1888 | 182.8 | 224.1; 160.6; 163.6 | 160.6 to 224.1 | 3.116 | 3.536; 2.88; 2.933 | 2.88 to 3.536 | 1.472 | 1.78; 1.314; 1.323 | 1.314 to 1.78 | 0.0009259 | 0.002778; 0; 0 | 0 to 0.002778 |
| few-shot | C0 | combined | 512 | 354/346/345 | 0.6803 | 0.6914; 0.6758; 0.6738 | 0.6738 to 0.6914 | 1901 | 1899; 1899; 1905 | 1899 to 1905 | 185.2 | 211.2; 171.7; 172.8 | 171.7 to 211.2 | 3.104 | 3.365; 2.962; 2.983 | 2.962 to 3.365 | 1.513 | 1.723; 1.403; 1.414 | 1.403 to 1.723 | 0.000651 | 0.001953; 0; 0 | 0 to 0.001953 |
| few-shot | A | humaneval | 152 | 12/11/11 | 0.07456 | 0.07895; 0.07237; 0.07237 | 0.07237 to 0.07895 | 1.532e+04 | 1.445e+04; 1.575e+04; 1.576e+04 | 1.445e+04 to 1.576e+04 | 1046 | 989.9; 1074; 1075 | 989.9 to 1075 | 22.51 | 21.26; 23.1; 23.16 | 21.26 to 23.16 | 2.402 | 2.407; 2.4; 2.4 | 2.4 to 2.407 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 360 | 33/34/34 | 0.09352 | 0.09167; 0.09444; 0.09444 | 0.09167 to 0.09444 | 1.111e+04 | 1.133e+04; 1.1e+04; 1.099e+04 | 1.099e+04 to 1.133e+04 | 731.9 | 747.3; 731; 717.4 | 717.4 to 747.3 | 17.52 | 18.47; 17.11; 16.98 | 16.98 to 18.47 | 2.329 | 2.379; 2.307; 2.299 | 2.299 to 2.379 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | combined | 512 | 45/45/45 | 0.08789 | 0.08789; 0.08789; 0.08789 | 0.08789 to 0.08789 | 1.216e+04 | 1.216e+04; 1.216e+04; 1.215e+04 | 1.215e+04 to 1.216e+04 | 810.6 | 812; 814.8; 804.8 | 804.8 to 814.8 | 18.76 | 19.22; 18.57; 18.49 | 18.49 to 19.22 | 2.35 | 2.387; 2.335; 2.329 | 2.329 to 2.387 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 152 | 100/98/102 | 0.6579 | 0.6579; 0.6447; 0.6711 | 0.6447 to 0.6711 | 3506 | 3505; 3580; 3434 | 3434 to 3580 | 304.9 | 303.9; 314.7; 296.3 | 296.3 to 314.7 | 5.026 | 5.024; 5.145; 4.909 | 4.909 to 5.145 | 3.292 | 3.285; 3.31; 3.28 | 3.28 to 3.31 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 360 | 218/220/220 | 0.6093 | 0.6056; 0.6111; 0.6111 | 0.6056 to 0.6111 | 3663 | 3661; 3630; 3697 | 3630 to 3697 | 369.9 | 348.3; 346.6; 414.8 | 346.6 to 414.8 | 5.994 | 5.876; 5.696; 6.409 | 5.696 to 6.409 | 3.609 | 3.51; 3.442; 3.876 | 3.442 to 3.876 | 0.001852 | 0.001389; 0.001389; 0.002778 | 0.001389 to 0.002778 |
| few-shot | B | combined | 512 | 318/318/322 | 0.6237 | 0.6211; 0.6211; 0.6289 | 0.6211 to 0.6289 | 3613 | 3612; 3615; 3613 | 3612 to 3615 | 349.5 | 334.3; 336.8; 377.2 | 334.3 to 377.2 | 5.689 | 5.608; 5.526; 5.934 | 5.526 to 5.934 | 3.515 | 3.443; 3.403; 3.699 | 3.403 to 3.699 | 0.001302 | 0.0009766; 0.0009766; 0.001953 | 0.0009766 to 0.001953 |
| few-shot | A_oracle | humaneval | 152 | 11/11/11 | 0.07237 | 0.07237; 0.07237; 0.07237 | 0.07237 to 0.07237 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 10.04 | 10; 10.04; 10.06 | 10 to 10.06 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 360 | 54/54/54 | 0.15 | 0.15; 0.15; 0.15 | 0.15 to 0.15 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.985 | 5.013; 4.968; 4.973 | 4.968 to 5.013 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 512 | 65/65/65 | 0.127 | 0.127; 0.127; 0.127 | 0.127 to 0.127 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 5.839 | 5.857; 5.827; 5.834 | 5.827 to 5.857 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 152 | 113/113/110 | 0.7368 | 0.7434; 0.7434; 0.7237 | 0.7237 to 0.7434 | 1585 | 1570; 1572; 1612 | 1570 to 1612 | 169.2 | 167; 169.5; 171 | 167 to 171 | 3.272 | 3.221; 3.245; 3.348 | 3.221 to 3.348 | 2.254 | 2.241; 2.273; 2.247 | 2.241 to 2.273 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 360 | 276/274/272 | 0.7611 | 0.7667; 0.7611; 0.7556 | 0.7556 to 0.7667 | 1615 | 1604; 1555; 1686 | 1555 to 1686 | 246.6 | 245.4; 186.3; 308.2 | 186.3 to 308.2 | 4.413 | 4.381; 3.799; 5.059 | 3.799 to 5.059 | 2.954 | 2.958; 2.486; 3.417 | 2.486 to 3.417 | 0.005556 | 0.005556; 0.002778; 0.008333 | 0.002778 to 0.008333 |
| few-shot | B_oracle | combined | 512 | 389/387/382 | 0.7539 | 0.7598; 0.7559; 0.7461 | 0.7461 to 0.7598 | 1606 | 1594; 1560; 1665 | 1560 to 1665 | 224.2 | 222.6; 181.4; 268.6 | 181.4 to 268.6 | 4.083 | 4.044; 3.637; 4.566 | 3.637 to 4.566 | 2.746 | 2.745; 2.423; 3.07 | 2.423 to 3.07 | 0.003906 | 0.003906; 0.001953; 0.005859 | 0.001953 to 0.005859 |
| thinking | C0 | humaneval | 152 | 133/129/134 | 0.8684 | 0.875; 0.8487; 0.8816 | 0.8487 to 0.8816 | 4300 | 4257; 4574; 4070 | 4070 to 4574 | 3996 | 3956; 4263; 3771 | 3771 to 4263 | 37.36 | 37.03; 39.85; 35.19 | 35.19 to 39.85 | 31.78 | 31.78; 33.23; 30.33 | 30.33 to 33.23 | 0.01316 | 0.01316; 0.01974; 0.006579 | 0.006579 to 0.01974 |
| thinking | C0 | mbpp | 360 | 268/272/277 | 0.7565 | 0.7444; 0.7556; 0.7694 | 0.7444 to 0.7694 | 3660 | 3729; 3718; 3534 | 3534 to 3729 | 3486 | 3552; 3543; 3363 | 3363 to 3552 | 32.29 | 32.94; 32.83; 31.12 | 31.12 to 32.94 | 23.82 | 23.92; 24.21; 23.34 | 23.34 to 24.21 | 0.006481 | 0.008333; 0.008333; 0.002778 | 0.002778 to 0.008333 |
| thinking | C0 | combined | 512 | 401/401/411 | 0.7897 | 0.7832; 0.7832; 0.8027 | 0.7832 to 0.8027 | 3869 | 3904; 3993; 3709 | 3709 to 3993 | 3652 | 3686; 3775; 3496 | 3496 to 3775 | 33.94 | 34.3; 35.09; 32.45 | 32.45 to 35.09 | 26.18 | 26.25; 26.88; 25.41 | 25.41 to 26.88 | 0.008464 | 0.009766; 0.01172; 0.003906 | 0.003906 to 0.01172 |
| thinking | A | humaneval | 152 | 13/10/10 | 0.07237 | 0.08553; 0.06579; 0.06579 | 0.06579 to 0.08553 | 3.957e+04 | 3.154e+04; 4.204e+04; 4.514e+04 | 3.154e+04 to 4.514e+04 | 3.633e+04 | 2.884e+04; 3.852e+04; 4.162e+04 | 2.884e+04 to 4.162e+04 | 338.7 | 268.3; 358.3; 389.4 | 268.3 to 389.4 | 24.77 | 23.66; 24.31; 26.36 | 23.66 to 26.36 | 0.01096 | 0.006579; 0.006579; 0.01974 | 0.006579 to 0.01974 |
| thinking | A | mbpp | 360 | 37/38/40 | 0.1065 | 0.1028; 0.1056; 0.1111 | 0.1028 to 0.1111 | 2.037e+04 | 2.2e+04; 2.014e+04; 1.895e+04 | 1.895e+04 to 2.2e+04 | 1.906e+04 | 2.065e+04; 1.882e+04; 1.77e+04 | 1.77e+04 to 2.065e+04 | 177.5 | 193.6; 174.6; 164.4 | 164.4 to 193.6 | 19.58 | 20.6; 19.15; 18.99 | 18.99 to 20.6 | 0.001852 | 0.002778; 0.002778; 0 | 0 to 0.002778 |
| thinking | A | combined | 512 | 50/48/50 | 0.09635 | 0.09766; 0.09375; 0.09766 | 0.09375 to 0.09766 | 2.446e+04 | 2.448e+04; 2.47e+04; 2.419e+04 | 2.419e+04 to 2.47e+04 | 2.273e+04 | 2.278e+04; 2.293e+04; 2.249e+04 | 2.249e+04 to 2.293e+04 | 211.8 | 213; 212.9; 209.4 | 209.4 to 213 | 21.12 | 21.51; 20.68; 21.17 | 20.68 to 21.51 | 0.004557 | 0.003906; 0.003906; 0.005859 | 0.003906 to 0.005859 |
| thinking | B | humaneval | 152 | 114/111/109 | 0.7325 | 0.75; 0.7303; 0.7171 | 0.7171 to 0.75 | 7653 | 7008; 7748; 8203 | 7008 to 8203 | 7075 | 6444; 7167; 7615 | 6444 to 7615 | 65.19 | 59.07; 65.95; 70.56 | 59.07 to 70.56 | 47.67 | 44.28; 48.13; 50.61 | 44.28 to 50.61 | 0.007737 | 0.0033; 0.0033; 0.01661 | 0.0033 to 0.01661 |
| thinking | B | mbpp | 360 | 201/201/209 | 0.5657 | 0.5583; 0.5583; 0.5806 | 0.5583 to 0.5806 | 8338 | 8617; 8385; 8011 | 8011 to 8617 | 7763 | 8035; 7801; 7452 | 7452 to 8035 | 71.33 | 74.11; 71.52; 68.35 | 68.35 to 74.11 | 40.26 | 41.3; 39.86; 39.61 | 39.61 to 41.3 | 0.001391 | 0.002782; 0.001391; 0 | 0 to 0.002782 |
| thinking | B | combined | 512 | 315/312/318 | 0.6152 | 0.6152; 0.6094; 0.6211 | 0.6094 to 0.6211 | 8090 | 8035; 8158; 8077 | 8035 to 8158 | 7514 | 7459; 7575; 7508 | 7459 to 7575 | 69.1 | 68.67; 69.54; 69.11 | 68.67 to 69.54 | 42.46 | 42.19; 42.31; 42.88 | 42.19 to 42.88 | 0.003263 | 0.002935; 0.001957; 0.004897 | 0.001957 to 0.004897 |
| thinking | A_oracle | humaneval | 152 | 11/11/11 | 0.07237 | 0.07237; 0.07237; 0.07237 | 0.07237 to 0.07237 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 10.04 | 10; 10.04; 10.06 | 10 to 10.06 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 360 | 54/54/54 | 0.15 | 0.15; 0.15; 0.15 | 0.15 to 0.15 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.985 | 5.013; 4.968; 4.973 | 4.968 to 5.013 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 512 | 65/65/65 | 0.127 | 0.127; 0.127; 0.127 | 0.127 to 0.127 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 5.839 | 5.857; 5.827; 5.834 | 5.827 to 5.857 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 152 | 116/107/111 | 0.7325 | 0.7632; 0.7039; 0.7303 | 0.7039 to 0.7632 | 4143 | 3946; 4306; 4176 | 3946 to 4306 | 3883 | 3697; 4036; 3916 | 3697 to 4036 | 36.24 | 34.46; 37.63; 36.62 | 34.46 to 37.63 | 26.3 | 26.11; 26.28; 26.5 | 26.11 to 26.5 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 360 | 223/228/244 | 0.6435 | 0.6194; 0.6333; 0.6778 | 0.6194 to 0.6778 | 4237 | 4209; 4326; 4176 | 4176 to 4326 | 3944 | 3905; 4028; 3898 | 3898 to 4028 | 37.31 | 36.91; 38.17; 36.84 | 36.84 to 38.17 | 23.62 | 22.5; 23.8; 24.57 | 22.5 to 24.57 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| thinking | B_oracle | combined | 512 | 339/335/355 | 0.6699 | 0.6621; 0.6543; 0.6934 | 0.6543 to 0.6934 | 4205 | 4119; 4319; 4176 | 4119 to 4319 | 3923 | 3834; 4031; 3903 | 3834 to 4031 | 36.95 | 36.07; 38; 36.77 | 36.07 to 38 | 24.41 | 23.57; 24.53; 25.14 | 23.57 to 25.14 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |

## Tokens by kind

Totals, and the median over tasks of a task's mean over its runs.

| configuration | condition | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|
| baseline | C0 | 268917 | 0 | 272137 | 137 | 0 | 136.7 |
| baseline | A | 261861 | 0 | 183328 | 145 | 0 | 101 |
| baseline | B | 557644 | 0 | 412847 | 342.5 | 0 | 206 |
| baseline | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| baseline | B_oracle | 296259 | 0 | 212054 | 183 | 0 | 92.5 |
| few-shot | C0 | 1792629 | 0 | 193799 | 1129 | 0 | 100 |
| few-shot | A | 1532133 | 0 | 109426 | 972 | 0 | 65 |
| few-shot | B | 3126796 | 0 | 334888 | 2015 | 0 | 162 |
| few-shot | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| few-shot | B_oracle | 1600323 | 0 | 259427 | 1032 | 0 | 95.33 |
| thinking | C0 | 262773 | 4211161 | 217141 | 133 | 1939 | 127 |
| thinking | A | 255717 | 3204199 | 159549 | 141 | 1464 | 89.17 |
| thinking | B | 544129 | 6763382 | 337343 | 333.5 | 3617 | 195.7 |
| thinking | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| thinking | B_oracle | 290115 | 3862721 | 172933 | 179 | 2144 | 98.83 |

## Tokens by stage (per call)

Each condition's tokens split into its LLM calls, as totals and per-task medians.

| configuration | condition | call | calls | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | C0 | 1536 | 268917 | 0 | 272137 | 137 | 0 | 136.7 |
| baseline | A | S1 | 1536 | 261861 | 0 | 183328 | 145 | 0 | 101 |
| baseline | B | S1 | 1536 | 261861 | 0 | 183328 | 145 | 0 | 101 |
| baseline | B | B | 1536 | 295783 | 0 | 229519 | 185 | 0 | 93.83 |
| baseline | B_oracle | BO | 1536 | 296259 | 0 | 212054 | 183 | 0 | 92.5 |
| few-shot | C0 | C0 | 1536 | 1792629 | 0 | 193799 | 1129 | 0 | 100 |
| few-shot | A | S1 | 1536 | 1532133 | 0 | 109426 | 972 | 0 | 65 |
| few-shot | B | S1 | 1536 | 1532133 | 0 | 109426 | 972 | 0 | 65 |
| few-shot | B | B | 1536 | 1594663 | 0 | 225462 | 1032 | 0 | 96.33 |
| few-shot | B_oracle | BO | 1536 | 1600323 | 0 | 259427 | 1032 | 0 | 95.33 |
| thinking | C0 | C0 | 1536 | 262773 | 4211161 | 217141 | 133 | 1939 | 127 |
| thinking | A | S1 | 1536 | 255717 | 3204199 | 159549 | 141 | 1464 | 89.17 |
| thinking | B | S1 | 1536 | 255717 | 3204199 | 159549 | 141 | 1464 | 89.17 |
| thinking | B | B | 1529 | 288412 | 3559183 | 177794 | 179 | 2000 | 102.3 |
| thinking | B_oracle | BO | 1536 | 290115 | 3862721 | 172933 | 179 | 2144 | 98.83 |

## Time by stage

Test seconds are measured but not charged; every other stage is charged.

| configuration | condition | prefill total s | decode total s | annotation total s | transpile total s | compile total s | test total s | prefill mean s per attempt | decode mean s per attempt | annotation mean s per attempt | transpile mean s per attempt | compile mean s per attempt | test mean s per attempt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 73.1 | 2329 | 0 | 0 | 1101 | 71.17 | 0.04759 | 1.516 | 0 | 0 | 0.7168 | 0.04634 |
| baseline | A | 71.81 | 1543 | 596.8 | 178.7 | 378.1 | 17.19 | 0.04675 | 1.005 | 0.3886 | 0.1164 | 0.2462 | 0.01119 |
| baseline | B | 147.8 | 3590 | 596.8 | 0 | 1201 | 32.11 | 0.09624 | 2.337 | 0.3886 | 0 | 0.7817 | 0.02091 |
| baseline | A_oracle | 0 | 0 | 601.9 | 178.8 | 358 | 4.275 | 0 | 0 | 0.3918 | 0.1164 | 0.2331 | 0.002783 |
| baseline | B_oracle | 76.57 | 1873 | 601.9 | 0 | 1268 | 32.95 | 0.04985 | 1.219 | 0.3918 | 0 | 0.8255 | 0.02145 |
| few-shot | C0 | 411.9 | 1706 | 0 | 0 | 1127 | 83.17 | 0.2682 | 1.111 | 0 | 0 | 0.7338 | 0.05415 |
| few-shot | A | 351.5 | 940.1 | 630.3 | 178.7 | 431.9 | 69.92 | 0.2288 | 0.6121 | 0.4103 | 0.1164 | 0.2812 | 0.04552 |
| few-shot | B | 715.2 | 2998 | 630.3 | 0 | 1108 | 68.75 | 0.4656 | 1.952 | 0.4103 | 0 | 0.7215 | 0.04476 |
| few-shot | A_oracle | 0 | 0 | 601.9 | 178.8 | 358 | 4.275 | 0 | 0 | 0.3918 | 0.1164 | 0.2331 | 0.002783 |
| few-shot | B_oracle | 365.4 | 2408 | 601.9 | 0 | 1349 | 37.42 | 0.2379 | 1.568 | 0.3918 | 0 | 0.8785 | 0.02436 |
| thinking | C0 | 71.51 | 3.994e+04 | 0 | 0 | 1142 | 50.56 | 0.04655 | 26 | 0 | 0 | 0.7436 | 0.03292 |
| thinking | A | 70.57 | 3.008e+04 | 623.3 | 177.9 | 392.5 | 66.98 | 0.04594 | 19.58 | 0.4058 | 0.1158 | 0.2555 | 0.04361 |
| thinking | B | 145.7 | 6.331e+04 | 623.3 | 0 | 1219 | 45.7 | 0.09488 | 41.22 | 0.4058 | 0 | 0.7935 | 0.02975 |
| thinking | A_oracle | 0 | 0 | 601.9 | 178.8 | 358 | 4.275 | 0 | 0 | 0.3918 | 0.1164 | 0.2331 | 0.002783 |
| thinking | B_oracle | 75.31 | 3.597e+04 | 601.9 | 0 | 1361 | 24.53 | 0.04903 | 23.42 | 0.3918 | 0 | 0.8861 | 0.01597 |

## Tasks never solved (any condition, configuration or run)

For hand inspection (§4.1). Known issues come from harness_validation.csv and reference_check.csv when they exist.

| task | source | attempts | failure steps | known issues |
|---|---|---|---|---|
| HumanEval_103_rounded_avg | humaneval | 45 | compile_error, failed_test, transpiler_rejection, truncation | stub does not compile, HumanEval-X solution rejected |
| HumanEval_125_split_words | humaneval | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | stub does not compile, HumanEval-X solution rejected |
| HumanEval_137_compare_one | humaneval | 45 | compile_error, transpiler_rejection | stub does not compile, HumanEval-X solution rejected |
| HumanEval_92_any_int | humaneval | 45 | compile_error, failed_test | asserts contradict each other, HumanEval-X solution rejected |
| mbpp_253_count_integer | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_255_combinations_colors | mbpp | 45 | compile_error, failed_test, transpiler_rejection, truncation | no |
| mbpp_278_count_first_elements | mbpp | 45 | compile_error | stub does not compile |
| mbpp_294_max_val | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_297_flatten_list | mbpp | 45 | compile_error, truncation | stub does not compile |
| mbpp_305_start_withp | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
| mbpp_396_check_char | mbpp | 45 | compile_error, failed_test | no |
| mbpp_410_min_val | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_440_find_adverb_position | mbpp | 45 | compile_error, failed_test, transpiler_rejection, truncation | no |
| mbpp_461_upper_ctr | mbpp | 45 | compile_error, failed_test, transpiler_rejection | no |
| mbpp_462_combinations_list | mbpp | 45 | compile_error, transpiler_rejection, truncation | stub does not compile |
| mbpp_563_extract_values | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_568_empty_list | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_579_find_dissimilar | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
| mbpp_584_find_adverbs | mbpp | 45 | compile_error, failed_test, transpiler_rejection | no |
| mbpp_585_expensive_items | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_607_find_literals | mbpp | 45 | compile_error | no |
| mbpp_640_remove_parenthesis | mbpp | 45 | compile_error, failed_test | no |
| mbpp_65_recursive_list_sum | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_67_bell_number | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection, truncation | no |
| mbpp_724_power_base_sum | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
| mbpp_737_check_str | mbpp | 45 | compile_error | no |
| mbpp_756_text_match_zero_one | mbpp | 45 | compile_error | no |
| mbpp_769_Diff | mbpp | 45 | compile_error, failed_test | no |
| mbpp_783_rgb_to_hsv | mbpp | 45 | compile_error, failed_test | no |

## Stage-1 pass rate

Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure.

| configuration | stage-1 attempts | Python ran | Python passed | pass rate | pass rate, per run | pass rate, range |
|---|---|---|---|---|---|---|
| baseline | 1536 | 1536 | 1194 | 0.7773 | 0.7812; 0.7734; 0.7773 | 0.7734 to 0.7812 |
| few-shot | 1536 | 1536 | 1142 | 0.7435 | 0.7422; 0.7402; 0.748 | 0.7402 to 0.748 |
| thinking | 1536 | 1529 | 1318 | 0.8581 | 0.8555; 0.8652; 0.8535 | 0.8535 to 0.8652 |

## Support rate

Share of py2many runs that produced C++, for the reference and for stage-1 inputs.

| input | configuration | transpiles | ok | support rate | rejections by reason |
|---|---|---|---|---|---|
| S1 | baseline | 1536 | 1074 | 0.6992 | crash: 1; failed: 461 |
| S1 | few-shot | 1536 | 1059 | 0.6895 | crash: 7; failed: 470 |
| S1 | thinking | 1529 | 1042 | 0.6815 | failed: 484; no_target_function: 3 |
| reference | - | 1536 | 1059 | 0.6895 | failed: 477 |

## Annotation status

RightTyper outcome on the reference and on stage-1 inputs; missing > 0 counts inputs that still lack an annotation.

| input | configuration | annotations | annotated | unannotated | missing > 0 | unannotated by reason |
|---|---|---|---|---|---|---|
| S1 | baseline | 1536 | 1532 | 4 | 0 | import_failed: 4 |
| S1 | few-shot | 1536 | 1528 | 8 | 0 | import_failed: 7; timeout: 1 |
| S1 | thinking | 1529 | 1526 | 3 | 0 | import_failed: 3 |
| reference | - | 1536 | 1536 | 0 | 0 |  |

## Adapter diagnostic

C++ that failed to compile: how much compiled on its own.

| condition | configuration | compile errors | standalone compiles, adapted TU fails | standalone also fails | not diagnosed |
|---|---|---|---|---|---|
| A | baseline | 908 | 3 | 905 | 0 |
| A | few-shot | 855 | 5 | 850 | 0 |
| A | thinking | 852 | 2 | 850 | 0 |
| A_oracle | - | 858 | 6 | 852 | 0 |
| B | baseline | 800 | 0 | 0 | 800 |
| B | few-shot | 211 | 0 | 0 | 211 |
| B | thinking | 415 | 0 | 0 | 415 |
| B_oracle | baseline | 768 | 0 | 0 | 768 |
| B_oracle | few-shot | 239 | 0 | 0 | 239 |
| B_oracle | thinking | 460 | 0 | 0 | 460 |
| C0 | baseline | 100 | 0 | 0 | 100 |
| C0 | few-shot | 98 | 0 | 0 | 98 |
| C0 | thinking | 98 | 0 | 0 | 98 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | True | 120 | 27678 |
| baseline | A | True | False | 1074 | 316760 |
| baseline | A | False | False | 342 | 100751 |
| baseline | B | True | True | 521 | 304709 |
| baseline | B | True | False | 673 | 403745 |
| baseline | B | False | True | 7 | 3874 |
| baseline | B | False | False | 335 | 258163 |
| few-shot | A | True | True | 135 | 138887 |
| few-shot | A | True | False | 1007 | 1074746 |
| few-shot | A | False | False | 394 | 427926 |
| few-shot | B | True | True | 941 | 2059967 |
| few-shot | B | True | False | 201 | 479291 |
| few-shot | B | False | True | 17 | 38158 |
| few-shot | B | False | False | 377 | 884268 |
| thinking | A | True | True | 148 | 266460 |
| thinking | A | True | False | 1170 | 2519005 |
| thinking | A | False | False | 218 | 834000 |
| thinking | B | True | True | 941 | 4476357 |
| thinking | B | True | False | 377 | 1718213 |
| thinking | B | False | True | 4 | 24658 |
| thinking | B | False | False | 214 | 1425626 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 342 | 0.02047 |
| few-shot | 394 | 0.04315 |
| thinking | 211 | 0.01896 |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 0.7412 | 0.8289 | -0.08772 | -0.1535 | -0.02851 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 715.6 | 491.4 | 224.2 | 159.9 | 304.3 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 354.4 | 207.5 | 146.9 | 108.8 | 192.3 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 3.109 | 1.829 | 1.28 | 0.9441 | 1.681 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 530.2 | 407.4 | 122.9 | 97.11 | 149.5 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 262.6 | 172 | 90.56 | 70.45 | 110.5 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 2.303 | 1.516 | 0.7871 | 0.6131 | 0.9632 | 152 | 113/110/115 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6704 | 0.7556 | -0.08519 | -0.1287 | -0.04444 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 413.4 | 317.9 | 95.46 | 52.86 | 158.4 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 210.5 | 128.6 | 81.95 | 49.46 | 138.4 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.867 | 1.132 | 0.735 | 0.4201 | 1.3 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 277.1 | 240.2 | 36.88 | 17.58 | 69.51 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 141.1 | 97.13 | 43.99 | 25.77 | 76.08 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.252 | 0.8554 | 0.3964 | 0.2163 | 0.7186 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.6914 | 0.7773 | -0.08594 | -0.1211 | -0.05013 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 509.7 | 372.9 | 136.8 | 99.72 | 186.9 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 256.4 | 153.5 | 102.8 | 75.73 | 143.7 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.263 | 1.353 | 0.9105 | 0.651 | 1.319 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 352.2 | 289.8 | 62.41 | 44.87 | 88.86 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 177.2 | 119.4 | 57.82 | 41.76 | 82.23 | 512 | 349/352/361 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.564 | 1.052 | 0.5124 | 0.3578 | 0.7565 | 512 | 349/352/361 | 400/396/398 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 0.7149 | 0.7632 | -0.04825 | -0.1141 | 0.01535 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 1953 | 1494 | 458.6 | 310.1 | 639.6 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 190.6 | 102.1 | 88.52 | 67.29 | 115.2 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 2.063 | 1.198 | 0.8655 | 0.6553 | 1.126 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 1396 | 1140 | 255.6 | 240.2 | 274.1 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 136.2 | 77.9 | 58.32 | 48.1 | 70.73 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 1.475 | 0.9139 | 0.5606 | 0.4697 | 0.6721 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | 0.6657 | 0.7352 | -0.06944 | -0.1111 | -0.0259 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | 1877 | 1413 | 464.8 | 347.5 | 593.4 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | 182.8 | 93.08 | 89.7 | 57.93 | 143.6 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | 2.007 | 1.102 | 0.9054 | 0.5759 | 1.462 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | 1250 | 1039 | 211.4 | 192 | 244.6 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | 121.9 | 68.43 | 53.5 | 34.97 | 86.11 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | 1.339 | 0.8101 | 0.5288 | 0.3426 | 0.8623 | 360 | 244/239/236 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 0.6803 | 0.7435 | -0.06315 | -0.1003 | -0.02799 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 1901 | 1437 | 463.4 | 369.8 | 568.3 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 185.2 | 95.82 | 89.42 | 65.29 | 128.2 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 2.025 | 1.131 | 0.8939 | 0.6489 | 1.286 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 1293 | 1069 | 224.5 | 208.6 | 249.7 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 126.2 | 71.24 | 54.93 | 40.95 | 79.13 | 512 | 354/346/345 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 1.379 | 0.8409 | 0.5383 | 0.3983 | 0.7832 | 512 | 354/346/345 | 380/379/383 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.8684 | 0.9452 | -0.07675 | -0.1184 | -0.04167 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 4300 | 2974 | 1326 | 957.8 | 1756 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 3996 | 2730 | 1267 | 908.6 | 1680 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 36.48 | 24.66 | 11.82 | 8.334 | 15.79 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 3731 | 2811 | 920.3 | 665.2 | 1191 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3468 | 2580 | 888 | 634.9 | 1156 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 31.65 | 23.3 | 8.346 | 5.803 | 11.03 | 152 | 133/129/134 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7565 | 0.8213 | -0.06481 | -0.09259 | -0.03889 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3660 | 2636 | 1025 | 758.8 | 1309 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3486 | 2466 | 1020 | 760.5 | 1298 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 31.32 | 22.01 | 9.315 | 6.881 | 11.91 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2768 | 2164 | 603.7 | 464.1 | 740.6 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2636 | 2025 | 610.8 | 472.2 | 746.6 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 23.69 | 18.07 | 5.613 | 4.259 | 6.952 | 360 | 268/272/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7897 | 0.8581 | -0.06836 | -0.09115 | -0.04753 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 3869 | 2746 | 1122 | 902.5 | 1363 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3652 | 2552 | 1100 | 884.5 | 1336 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 33 | 22.88 | 10.13 | 8.071 | 12.39 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 3054 | 2356 | 697.7 | 569.6 | 827.9 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2883 | 2190 | 693.1 | 565.9 | 822.2 | 512 | 401/401/411 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 26.05 | 19.63 | 6.425 | 5.179 | 7.701 | 512 | 401/401/411 | 438/443/437 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0.04605 | 0.7412 | -0.6952 | -0.7588 | -0.6206 | 152 | 7/7/7 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | 8846 | 715.6 | 8130 | 4335 | 2.085e+04 | 152 | 7/7/7 | 113/110/115 | 1 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | 3735 | 354.4 | 3380 | 1778 | 8959 | 152 | 7/7/7 | 113/110/115 | 1 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | 48.88 | 4.079 | 44.8 | 24.17 | 114.7 | 152 | 7/7/7 | 113/110/115 | 1 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.09167 | 0.6704 | -0.5787 | -0.6306 | -0.5269 | 360 | 34/30/35 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 2632 | 413.4 | 2219 | 1576 | 3335 | 360 | 34/30/35 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 1064 | 210.5 | 853.6 | 587.7 | 1313 | 360 | 34/30/35 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 17.68 | 2.935 | 14.74 | 10.49 | 22.01 | 360 | 34/30/35 | 236/242/246 | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.07812 | 0.6914 | -0.6133 | -0.6562 | -0.5736 | 512 | 41/37/42 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 3721 | 509.7 | 3211 | 2377 | 4606 | 512 | 41/37/42 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 1532 | 256.4 | 1276 | 915.2 | 1852 | 512 | 41/37/42 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 23.14 | 3.3 | 19.84 | 14.7 | 28.41 | 512 | 41/37/42 | 349/352/361 | 0 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.4079 | 0.7412 | -0.3333 | -0.4189 | -0.2478 | 152 | 65/62/59 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 1788 | 715.6 | 1072 | 810.4 | 1465 | 152 | 65/62/59 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 729.8 | 354.4 | 375.4 | 264 | 540.5 | 152 | 65/62/59 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 9.324 | 4.079 | 5.246 | 3.838 | 7.348 | 152 | 65/62/59 | 113/110/115 | 0 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.3167 | 0.6704 | -0.3537 | -0.4093 | -0.2972 | 360 | 113/111/118 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 1870 | 413.4 | 1457 | 1147 | 1852 | 360 | 113/111/118 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 813.3 | 210.5 | 602.8 | 400.2 | 878.1 | 360 | 113/111/118 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 11.15 | 2.935 | 8.214 | 5.863 | 11.29 | 360 | 113/111/118 | 236/242/246 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.3438 | 0.6914 | -0.3477 | -0.3926 | -0.304 | 512 | 178/173/177 | 349/352/361 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 1840 | 509.7 | 1330 | 1126 | 1598 | 512 | 178/173/177 | 349/352/361 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 783.4 | 256.4 | 527 | 398 | 699.1 | 512 | 178/173/177 | 349/352/361 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 10.5 | 3.3 | 7.198 | 5.723 | 9.155 | 512 | 178/173/177 | 349/352/361 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.07237 | 0.4408 | -0.3684 | -0.4474 | -0.2894 | 152 | 11/11/11 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 722.1 | -722.1 | -877.6 | -613.8 | 152 | 11/11/11 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 281.4 | -281.4 | -346.6 | -234.2 | 152 | 11/11/11 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | 10.04 | 4.828 | 5.207 | 1.647 | 16.67 | 152 | 11/11/11 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.15 | 0.4352 | -0.2852 | -0.3334 | -0.237 | 360 | 54/54/54 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 772.4 | -772.4 | -991.2 | -629.1 | 360 | 54/54/54 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 330.2 | -330.2 | -524.9 | -213.7 | 360 | 54/54/54 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 4.985 | 6.056 | -1.071 | -3.125 | 0.6735 | 360 | 54/54/54 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.127 | 0.4368 | -0.3099 | -0.3509 | -0.2708 | 512 | 65/65/65 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 756.9 | -756.9 | -915.2 | -647.2 | 512 | 65/65/65 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 315.3 | -315.3 | -449.4 | -230.4 | 512 | 65/65/65 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 5.839 | 5.685 | 0.1541 | -1.337 | 1.814 | 512 | 65/65/65 | 228/222/221 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.07456 | 0.7149 | -0.6404 | -0.7105 | -0.5636 | 152 | 12/11/11 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 1.532e+04 | 1953 | 1.337e+04 | 7703 | 2.936e+04 | 152 | 12/11/11 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 1046 | 190.6 | 855.8 | 460.6 | 1951 | 152 | 12/11/11 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 22.51 | 3.075 | 19.43 | 11.08 | 42.16 | 152 | 12/11/11 | 110/107/109 | 0 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.09352 | 0.6657 | -0.5722 | -0.6213 | -0.5222 | 360 | 33/34/34 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 1.111e+04 | 1877 | 9230 | 6435 | 1.399e+04 | 360 | 33/34/34 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 731.9 | 182.8 | 549.1 | 356.1 | 862.4 | 360 | 33/34/34 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 17.52 | 3.116 | 14.4 | 10.04 | 21.86 | 360 | 33/34/34 | 244/239/236 | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.08789 | 0.6803 | -0.5924 | -0.6367 | -0.5514 | 512 | 45/45/45 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 1.216e+04 | 1901 | 1.026e+04 | 7534 | 1.44e+04 | 512 | 45/45/45 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 810.6 | 185.2 | 625.3 | 436.9 | 913.9 | 512 | 45/45/45 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 18.76 | 3.104 | 15.66 | 11.45 | 21.97 | 512 | 45/45/45 | 354/346/345 | 0 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.6579 | 0.7149 | -0.05702 | -0.1207 | 0.008772 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 3506 | 1953 | 1553 | 1258 | 1920 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 304.9 | 190.6 | 114.3 | 87.22 | 147.7 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 5.026 | 3.075 | 1.951 | 1.522 | 2.468 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.6093 | 0.6657 | -0.05648 | -0.09722 | -0.01389 | 360 | 218/220/220 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 3663 | 1877 | 1785 | 1525 | 2092 | 360 | 218/220/220 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 369.9 | 182.8 | 187.1 | 64.71 | 360.7 | 360 | 218/220/220 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 5.994 | 3.116 | 2.878 | 1.583 | 4.726 | 360 | 218/220/220 | 244/239/236 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.6237 | 0.6803 | -0.05664 | -0.09115 | -0.01953 | 512 | 318/318/322 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 3613 | 1901 | 1713 | 1502 | 1941 | 512 | 318/318/322 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 349.5 | 185.2 | 164.2 | 82.07 | 282.2 | 512 | 318/318/322 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 5.689 | 3.104 | 2.586 | 1.698 | 3.826 | 512 | 318/318/322 | 354/346/345 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.07237 | 0.7368 | -0.6645 | -0.739 | -0.5855 | 152 | 11/11/11 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1585 | -1585 | -1759 | -1449 | 152 | 11/11/11 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 169.2 | -169.2 | -194.1 | -148.2 | 152 | 11/11/11 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 10.04 | 3.272 | 6.764 | 3.15 | 18.38 | 152 | 11/11/11 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.15 | 0.7611 | -0.6111 | -0.6574 | -0.5611 | 360 | 54/54/54 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1615 | -1615 | -1817 | -1466 | 360 | 54/54/54 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 246.6 | -246.6 | -411.5 | -127.9 | 360 | 54/54/54 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 4.985 | 4.413 | 0.5716 | -1.313 | 2.318 | 360 | 54/54/54 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.127 | 0.7539 | -0.627 | -0.6686 | -0.5853 | 512 | 65/65/65 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1606 | -1606 | -1751 | -1485 | 512 | 65/65/65 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 224.2 | -224.2 | -343 | -138.4 | 512 | 65/65/65 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 5.839 | 4.083 | 1.757 | 0.2078 | 3.421 | 512 | 65/65/65 | 389/387/382 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.07237 | 0.8684 | -0.7961 | -0.8487 | -0.7368 | 152 | 13/10/10 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 3.957e+04 | 4300 | 3.527e+04 | 2.096e+04 | 7.661e+04 | 152 | 13/10/10 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 3.633e+04 | 3996 | 3.233e+04 | 1.909e+04 | 7.028e+04 | 152 | 13/10/10 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 338.7 | 37.36 | 301.3 | 177.3 | 656.4 | 152 | 13/10/10 | 133/129/134 | 0 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1065 | 0.7565 | -0.65 | -0.6972 | -0.6037 | 360 | 37/38/40 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 2.037e+04 | 3660 | 1.671e+04 | 1.195e+04 | 2.417e+04 | 360 | 37/38/40 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.906e+04 | 3486 | 1.557e+04 | 1.111e+04 | 2.261e+04 | 360 | 37/38/40 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 177.5 | 32.29 | 145.3 | 103.7 | 211.2 | 360 | 37/38/40 | 268/272/277 | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.09635 | 0.7897 | -0.6934 | -0.7298 | -0.6569 | 512 | 50/48/50 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 2.446e+04 | 3869 | 2.059e+04 | 1.542e+04 | 2.869e+04 | 512 | 50/48/50 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 2.273e+04 | 3652 | 1.908e+04 | 1.425e+04 | 2.663e+04 | 512 | 50/48/50 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 211.8 | 33.94 | 177.8 | 132.7 | 249.2 | 512 | 50/48/50 | 401/401/411 | 0 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.7325 | 0.8684 | -0.136 | -0.193 | -0.08333 | 152 | 114/111/109 | 133/129/134 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 7653 | 4300 | 3353 | 2722 | 4154 | 152 | 114/111/109 | 133/129/134 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 7075 | 3996 | 3079 | 2480 | 3844 | 152 | 114/111/109 | 133/129/134 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 65.19 | 37.36 | 27.83 | 22.12 | 35.18 | 152 | 114/111/109 | 133/129/134 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.5657 | 0.7565 | -0.1907 | -0.2306 | -0.15 | 360 | 201/201/209 | 268/272/277 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 8338 | 3660 | 4678 | 4070 | 5403 | 360 | 201/201/209 | 268/272/277 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 7763 | 3486 | 4277 | 3705 | 4954 | 360 | 201/201/209 | 268/272/277 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 71.33 | 32.29 | 39.03 | 33.73 | 45.36 | 360 | 201/201/209 | 268/272/277 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.6152 | 0.7897 | -0.1745 | -0.2083 | -0.1413 | 512 | 315/312/318 | 401/401/411 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 8090 | 3869 | 4221 | 3764 | 4754 | 512 | 315/312/318 | 401/401/411 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 7514 | 3652 | 3862 | 3425 | 4362 | 512 | 315/312/318 | 401/401/411 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 69.1 | 33.94 | 35.16 | 30.98 | 39.92 | 512 | 315/312/318 | 401/401/411 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.07237 | 0.7325 | -0.6601 | -0.7259 | -0.5943 | 152 | 11/11/11 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4143 | -4143 | -4688 | -3683 | 152 | 11/11/11 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3883 | -3883 | -4399 | -3440 | 152 | 11/11/11 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | 10.04 | 36.24 | -26.2 | -31.89 | -14.67 | 152 | 11/11/11 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.15 | 0.6435 | -0.4935 | -0.5407 | -0.4435 | 360 | 54/54/54 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4237 | -4237 | -4672 | -3844 | 360 | 54/54/54 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3944 | -3944 | -4362 | -3566 | 360 | 54/54/54 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 4.985 | 37.31 | -32.32 | -36.04 | -28.94 | 360 | 54/54/54 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.127 | 0.6699 | -0.543 | -0.5827 | -0.5045 | 512 | 65/65/65 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4205 | -4205 | -4530 | -3902 | 512 | 65/65/65 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3923 | -3923 | -4239 | -3633 | 512 | 65/65/65 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 5.839 | 36.95 | -31.11 | -33.82 | -28.43 | 512 | 65/65/65 | 339/335/355 | 0 |

## RQ3: thinking and few-shot against baseline

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.7149 | 0.7412 | -0.02632 | -0.07681 | 0.02632 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1953 | 715.6 | 1237 | 1105 | 1408 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 190.6 | 354.4 | -163.8 | -199.5 | -132.5 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 3.075 | 4.079 | -1.003 | -1.368 | -0.6738 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.6657 | 0.6704 | -0.00463 | -0.03243 | 0.025 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 1877 | 413.4 | 1464 | 1368 | 1579 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 182.8 | 210.5 | -27.73 | -37.97 | -18.61 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 3.116 | 2.935 | 0.1808 | 0.02484 | 0.3357 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.6803 | 0.6914 | -0.01107 | -0.03711 | 0.01432 | 512 | 354/346/345 | 349/352/361 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 1901 | 509.7 | 1391 | 1304 | 1485 | 512 | 354/346/345 | 349/352/361 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 185.2 | 256.4 | -71.14 | -84.9 | -58.9 | 512 | 354/346/345 | 349/352/361 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 3.104 | 3.3 | -0.1966 | -0.3618 | -0.04491 | 512 | 354/346/345 | 349/352/361 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.8684 | 0.7412 | 0.1272 | 0.06798 | 0.193 | 152 | 133/129/134 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 4300 | 715.6 | 3584 | 3083 | 4195 | 152 | 133/129/134 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 3996 | 354.4 | 3642 | 3139 | 4241 | 152 | 133/129/134 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 37.36 | 4.079 | 33.28 | 28.4 | 39.37 | 152 | 133/129/134 | 113/110/115 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7565 | 0.6704 | 0.08611 | 0.05 | 0.1213 | 360 | 268/272/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3660 | 413.4 | 3247 | 2910 | 3653 | 360 | 268/272/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3486 | 210.5 | 3275 | 2938 | 3684 | 360 | 268/272/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 32.29 | 2.935 | 29.36 | 26.17 | 33.19 | 360 | 268/272/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7897 | 0.6914 | 0.09831 | 0.06706 | 0.1283 | 512 | 401/401/411 | 349/352/361 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 3869 | 509.7 | 3359 | 3062 | 3673 | 512 | 401/401/411 | 349/352/361 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3652 | 256.4 | 3396 | 3096 | 3715 | 512 | 401/401/411 | 349/352/361 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 33.94 | 3.3 | 30.64 | 27.78 | 33.66 | 512 | 401/401/411 | 349/352/361 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.07456 | 0.04605 | 0.02851 | 0.002193 | 0.05921 | 152 | 12/11/11 | 7/7/7 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 1.532e+04 | 8846 | 6473 | -3909 | 1.622e+04 | 152 | 12/11/11 | 7/7/7 | 1 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 1046 | 3735 | -2688 | -7951 | -1298 | 152 | 12/11/11 | 7/7/7 | 1 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 22.51 | 48.88 | -26.37 | -92.79 | -9.13 | 152 | 12/11/11 | 7/7/7 | 1 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.09352 | 0.09167 | 0.001852 | -0.01667 | 0.02039 | 360 | 33/34/34 | 34/30/35 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 1.111e+04 | 2632 | 8475 | 6191 | 1.233e+04 | 360 | 33/34/34 | 34/30/35 | 0 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 731.9 | 1064 | -332.2 | -615.2 | -148.7 | 360 | 33/34/34 | 34/30/35 | 0 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 17.52 | 17.68 | -0.1579 | -4.225 | 3.876 | 360 | 33/34/34 | 34/30/35 | 0 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.08789 | 0.07812 | 0.009766 | -0.005859 | 0.02539 | 512 | 45/45/45 | 41/37/42 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 1.216e+04 | 3721 | 8439 | 6312 | 1.172e+04 | 512 | 45/45/45 | 41/37/42 | 0 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 810.6 | 1532 | -721.6 | -1141 | -463.7 | 512 | 45/45/45 | 41/37/42 | 0 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 18.76 | 23.14 | -4.384 | -9.896 | -0.3887 | 512 | 45/45/45 | 41/37/42 | 0 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.07237 | 0.04605 | 0.02632 | -0.004386 | 0.0614 | 152 | 13/10/10 | 7/7/7 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 3.957e+04 | 8846 | 3.073e+04 | 1.687e+04 | 6.677e+04 | 152 | 13/10/10 | 7/7/7 | 1 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 3.633e+04 | 3735 | 3.259e+04 | 2.004e+04 | 6.752e+04 | 152 | 13/10/10 | 7/7/7 | 1 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 338.7 | 48.88 | 289.8 | 174 | 612.5 | 152 | 13/10/10 | 7/7/7 | 1 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.1065 | 0.09167 | 0.01481 | -0.008333 | 0.03981 | 360 | 37/38/40 | 34/30/35 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 2.037e+04 | 2632 | 1.773e+04 | 1.332e+04 | 2.49e+04 | 360 | 37/38/40 | 34/30/35 | 0 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 1.906e+04 | 1064 | 1.799e+04 | 1.366e+04 | 2.496e+04 | 360 | 37/38/40 | 34/30/35 | 0 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 177.5 | 17.68 | 159.9 | 120.4 | 223.1 | 360 | 37/38/40 | 34/30/35 | 0 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.09635 | 0.07812 | 0.01823 | -0.000651 | 0.03646 | 512 | 50/48/50 | 41/37/42 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 2.446e+04 | 3721 | 2.074e+04 | 1.602e+04 | 2.818e+04 | 512 | 50/48/50 | 41/37/42 | 0 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 2.273e+04 | 1532 | 2.12e+04 | 1.647e+04 | 2.846e+04 | 512 | 50/48/50 | 41/37/42 | 0 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 211.8 | 23.14 | 188.6 | 146.4 | 254.7 | 512 | 50/48/50 | 41/37/42 | 0 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.6579 | 0.4079 | 0.25 | 0.1689 | 0.3377 | 152 | 100/98/102 | 65/62/59 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 3506 | 1788 | 1718 | 1283 | 2126 | 152 | 100/98/102 | 65/62/59 | 0 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 304.9 | 729.8 | -424.9 | -578.1 | -318.4 | 152 | 100/98/102 | 65/62/59 | 0 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 5.026 | 9.324 | -4.298 | -6.312 | -2.922 | 152 | 100/98/102 | 65/62/59 | 0 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.6093 | 0.3167 | 0.2926 | 0.2398 | 0.3454 | 360 | 218/220/220 | 113/111/118 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 3663 | 1870 | 1793 | 1427 | 2148 | 360 | 218/220/220 | 113/111/118 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 369.9 | 813.3 | -443.4 | -650.4 | -290 | 360 | 218/220/220 | 113/111/118 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 5.994 | 11.15 | -5.156 | -7.6 | -3.3 | 360 | 218/220/220 | 113/111/118 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.6237 | 0.3438 | 0.2799 | 0.2376 | 0.3262 | 512 | 318/318/322 | 178/173/177 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 3613 | 1840 | 1774 | 1491 | 2029 | 512 | 318/318/322 | 178/173/177 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 349.5 | 783.4 | -433.9 | -574.9 | -325.5 | 512 | 318/318/322 | 178/173/177 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 5.689 | 10.5 | -4.809 | -6.47 | -3.519 | 512 | 318/318/322 | 178/173/177 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.7325 | 0.4079 | 0.3246 | 0.2522 | 0.3991 | 152 | 114/111/109 | 65/62/59 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 7653 | 1788 | 5865 | 5023 | 6883 | 152 | 114/111/109 | 65/62/59 | 0 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 7075 | 729.8 | 6346 | 5529 | 7355 | 152 | 114/111/109 | 65/62/59 | 0 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 65.19 | 9.324 | 55.87 | 48.08 | 65.32 | 152 | 114/111/109 | 65/62/59 | 0 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.5657 | 0.3167 | 0.2491 | 0.2037 | 0.2954 | 360 | 201/201/209 | 113/111/118 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 8338 | 1870 | 6468 | 5726 | 7351 | 360 | 201/201/209 | 113/111/118 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 7763 | 813.3 | 6949 | 6208 | 7818 | 360 | 201/201/209 | 113/111/118 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 71.33 | 11.15 | 60.18 | 53.32 | 68.1 | 360 | 201/201/209 | 113/111/118 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.6152 | 0.3438 | 0.2715 | 0.2331 | 0.3086 | 512 | 315/312/318 | 178/173/177 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 8090 | 1840 | 6250 | 5680 | 6842 | 512 | 315/312/318 | 178/173/177 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 7514 | 783.4 | 6731 | 6157 | 7324 | 512 | 315/312/318 | 178/173/177 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 69.1 | 10.5 | 58.61 | 53.32 | 64.07 | 512 | 315/312/318 | 178/173/177 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7368 | 0.4408 | 0.2961 | 0.2149 | 0.3772 | 152 | 113/113/110 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1585 | 722.1 | 862.8 | 707.7 | 1012 | 152 | 113/113/110 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 169.2 | 281.4 | -112.2 | -166.9 | -74.2 | 152 | 113/113/110 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.272 | 4.828 | -1.556 | -2.452 | -0.9171 | 152 | 113/113/110 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7611 | 0.4352 | 0.3259 | 0.2731 | 0.3778 | 360 | 276/274/272 | 158/158/154 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1615 | 772.4 | 842.6 | 664.8 | 1024 | 360 | 276/274/272 | 158/158/154 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 246.6 | 330.2 | -83.57 | -243.9 | 71.89 | 360 | 276/274/272 | 158/158/154 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.413 | 6.056 | -1.643 | -3.391 | 0.03674 | 360 | 276/274/272 | 158/158/154 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7539 | 0.4368 | 0.3171 | 0.2741 | 0.3613 | 512 | 389/387/382 | 228/222/221 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1606 | 756.9 | 849.3 | 715.7 | 982.6 | 512 | 389/387/382 | 228/222/221 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 224.2 | 315.3 | -91.11 | -195.6 | 18.86 | 512 | 389/387/382 | 228/222/221 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.083 | 5.685 | -1.603 | -2.76 | -0.4164 | 512 | 389/387/382 | 228/222/221 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.7325 | 0.4408 | 0.2917 | 0.2237 | 0.364 | 152 | 116/107/111 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4143 | 722.1 | 3421 | 3013 | 3897 | 152 | 116/107/111 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3883 | 281.4 | 3602 | 3186 | 4090 | 152 | 116/107/111 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 36.24 | 4.828 | 31.41 | 27.65 | 35.85 | 152 | 116/107/111 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6435 | 0.4352 | 0.2083 | 0.1648 | 0.2528 | 360 | 223/228/244 | 158/158/154 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4237 | 772.4 | 3464 | 3099 | 3868 | 360 | 223/228/244 | 158/158/154 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3944 | 330.2 | 3613 | 3235 | 4012 | 360 | 223/228/244 | 158/158/154 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 37.31 | 6.056 | 31.25 | 27.84 | 34.92 | 360 | 223/228/244 | 158/158/154 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6699 | 0.4368 | 0.2331 | 0.1966 | 0.2708 | 512 | 339/335/355 | 228/222/221 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4205 | 756.9 | 3448 | 3164 | 3732 | 512 | 339/335/355 | 228/222/221 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3923 | 315.3 | 3607 | 3323 | 3903 | 512 | 339/335/355 | 228/222/221 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 36.95 | 5.685 | 31.26 | 28.61 | 33.9 | 512 | 339/335/355 | 228/222/221 | 0 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0.127 |  | 0 |  |  | 512 | 65/65/65 |  |  |

## A_oracle determinism across runs

Annotated code, py2many output and outcome should not vary.

| field | tasks compared (two or more runs) | tasks that differ | differing tasks |
|---|---|---|---|
| annotated code | 512 | 0 |  |
| py2many output | 512 | 4 | HumanEval_106_f; mbpp_463_max_subarray_product; mbpp_576_is_Sub_Array; mbpp_622_get_median |
| outcome | 512 | 0 |  |

## Simulated lower generation caps

Calls longer than the cap are cut there and fail; cost is recharged at the call's own decode rate.

| cap | configuration | condition | pass@1 | solved per run | tokens per correct (total) | tokens per correct (generated) | seconds per correct | truncation rate |
|---|---|---|---|---|---|---|---|---|
| 2048 | baseline | C0 | 0.6914 | 349/352/361 | 496.1 | 242.8 | 3.163 | 0.000651 |
| 2048 | baseline | A | 0.07812 | 41/37/42 | 3721 | 1532 | 23.14 | 0 |
| 2048 | baseline | B | 0.3438 | 178/173/177 | 1730 | 673.5 | 9.382 | 0.001302 |
| 2048 | baseline | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 2048 | baseline | B_oracle | 0.4368 | 228/222/221 | 693.5 | 251.9 | 5.039 | 0.001953 |
| 2048 | few-shot | C0 | 0.6803 | 354/346/345 | 1887 | 171.7 | 2.964 | 0.000651 |
| 2048 | few-shot | A | 0.08789 | 45/45/45 | 1.216e+04 | 810.6 | 18.76 | 0 |
| 2048 | few-shot | B | 0.6237 | 318/318/322 | 3554 | 289.7 | 5.072 | 0.001302 |
| 2048 | few-shot | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 2048 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1532 | 149.8 | 3.313 | 0.003906 |
| 2048 | thinking | C0 | 0.431 | 227/208/227 | 4262 | 3865 | 35.11 | 0.5091 |
| 2048 | thinking | A | 0.07292 | 35/38/39 | 2.209e+04 | 1.98e+04 | 181.5 | 0.3385 |
| 2048 | thinking | B | 0.2578 | 126/131/139 | 1.049e+04 | 9394 | 84.88 | 0.3429 |
| 2048 | thinking | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 2048 | thinking | B_oracle | 0.2982 | 148/156/154 | 6153 | 5519 | 51.5 | 0.5182 |
| 4096 | baseline | C0 | 0.6914 | 349/352/361 | 498 | 244.8 | 3.182 | 0.000651 |
| 4096 | baseline | A | 0.07812 | 41/37/42 | 3721 | 1532 | 23.14 | 0 |
| 4096 | baseline | B | 0.3438 | 178/173/177 | 1746 | 689.2 | 9.542 | 0.001302 |
| 4096 | baseline | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 4096 | baseline | B_oracle | 0.4368 | 228/222/221 | 702.6 | 261 | 5.131 | 0.001953 |
| 4096 | few-shot | C0 | 0.6803 | 354/346/345 | 1889 | 173.7 | 2.984 | 0.000651 |
| 4096 | few-shot | A | 0.08789 | 45/45/45 | 1.216e+04 | 810.6 | 18.76 | 0 |
| 4096 | few-shot | B | 0.6237 | 318/318/322 | 3562 | 298.3 | 5.161 | 0.001302 |
| 4096 | few-shot | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 4096 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1542 | 160.4 | 3.423 | 0.003906 |
| 4096 | thinking | C0 | 0.6673 | 337/337/351 | 3755 | 3499 | 32.1 | 0.2038 |
| 4096 | thinking | A | 0.09115 | 47/46/47 | 2.228e+04 | 2.046e+04 | 188.7 | 0.1172 |
| 4096 | thinking | B | 0.5026 | 269/253/250 | 8016 | 7364 | 67.11 | 0.1148 |
| 4096 | thinking | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 4096 | thinking | B_oracle | 0.5462 | 279/277/283 | 4614 | 4269 | 39.98 | 0.1816 |
| 8192 | baseline | C0 | 0.6914 | 349/352/361 | 501.9 | 248.6 | 3.222 | 0.000651 |
| 8192 | baseline | A | 0.07812 | 41/37/42 | 3721 | 1532 | 23.14 | 0 |
| 8192 | baseline | B | 0.3438 | 178/173/177 | 1777 | 720.6 | 9.861 | 0.001302 |
| 8192 | baseline | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 8192 | baseline | B_oracle | 0.4368 | 228/222/221 | 720.7 | 279.1 | 5.316 | 0.001953 |
| 8192 | few-shot | C0 | 0.6803 | 354/346/345 | 1893 | 177.5 | 3.024 | 0.000651 |
| 8192 | few-shot | A | 0.08789 | 45/45/45 | 1.216e+04 | 810.6 | 18.76 | 0 |
| 8192 | few-shot | B | 0.6237 | 318/318/322 | 3579 | 315.3 | 5.337 | 0.001302 |
| 8192 | few-shot | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 8192 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1564 | 181.7 | 3.643 | 0.003906 |
| 8192 | thinking | C0 | 0.7715 | 391/391/403 | 3779 | 3557 | 32.91 | 0.03906 |
| 8192 | thinking | A | 0.0944 | 48/48/49 | 2.4e+04 | 2.224e+04 | 206.3 | 0.02604 |
| 8192 | thinking | B | 0.6003 | 307/306/309 | 7924 | 7343 | 67.32 | 0.02045 |
| 8192 | thinking | A_oracle | 0.127 | 65/65/65 | 0 | 0 | 5.839 | 0 |
| 8192 | thinking | B_oracle | 0.6615 | 336/332/348 | 4207 | 3921 | 36.9 | 0.01432 |
