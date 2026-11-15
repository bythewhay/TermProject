# Analysis summary

Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3. Runs: 1, 2, 3. 512 tasks, 23040 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Tokens of a correct attempt is the mean over a run's solved attempts alone, failures left out. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens of a correct attempt (total) | tokens of a correct attempt (total), per run | tokens of a correct attempt (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 152 | 113/110/115 | 0.7412 | 0.7434; 0.7237; 0.7566 | 0.7237 to 0.7566 | 715.6 | 711.9; 735.3; 699.7 | 699.7 to 735.3 | 502.4 | 500.7; 501.3; 505.1 | 500.7 to 505.1 | 354.4 | 351.8; 365.5; 345.9 | 345.9 to 365.5 | 4.079 | 4.052; 4.196; 3.987 | 3.987 to 4.196 | 2.424 | 2.415; 2.443; 2.415 | 2.415 to 2.443 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 360 | 236/242/246 | 0.6704 | 0.6556; 0.6722; 0.6833 | 0.6556 to 0.6833 | 413.4 | 399.9; 456.7; 383.5 | 383.5 to 456.7 | 246.9 | 247.3; 246.8; 246.5 | 246.5 to 247.3 | 210.5 | 192.5; 254.5; 184.6 | 184.6 to 254.5 | 2.935 | 2.757; 3.387; 2.662 | 2.662 to 3.387 | 1.375 | 1.224; 1.677; 1.225 | 1.224 to 1.677 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| baseline | C0 | combined | 512 | 349/352/361 | 0.6914 | 0.6816; 0.6875; 0.7051 | 0.6816 to 0.7051 | 509.7 | 500.9; 543.8; 484.2 | 484.2 to 543.8 | 328.2 | 329.3; 326.3; 328.9 | 326.3 to 329.3 | 256.4 | 244.1; 289.1; 235.9 | 235.9 to 289.1 | 3.3 | 3.177; 3.64; 3.084 | 3.084 to 3.64 | 1.687 | 1.577; 1.904; 1.578 | 1.577 to 1.904 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |
| baseline | A | humaneval | 152 | 14/13/13 | 0.08772 | 0.09211; 0.08553; 0.08553 | 0.08553 to 0.09211 | 4649 | 4447; 4757; 4743 | 4447 to 4757 | 364.6 | 377.3; 369.2; 347.4 | 347.4 to 377.3 | 1963 | 1891; 2005; 1991 | 1891 to 2005 | 26.85 | 25.73; 27.43; 27.4 | 25.73 to 27.43 | 2.984 | 2.999; 2.977; 2.977 | 2.977 to 2.999 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | mbpp | 360 | 55/51/58 | 0.1519 | 0.1528; 0.1417; 0.1611 | 0.1417 to 0.1611 | 1586 | 1572; 1692; 1494 | 1494 to 1692 | 220.4 | 221.4; 218.7; 221.2 | 218.7 to 221.4 | 641.3 | 635.6; 682.4; 605.9 | 605.9 to 682.4 | 11.28 | 11.16; 12.03; 10.65 | 10.65 to 12.03 | 2.33 | 2.321; 2.334; 2.335 | 2.321 to 2.335 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | combined | 512 | 69/64/71 | 0.1328 | 0.1348; 0.125; 0.1387 | 0.125 to 0.1387 | 2186 | 2155; 2315; 2089 | 2089 to 2315 | 248.9 | 253; 249.3; 244.3 | 244.3 to 253 | 900.3 | 890.4; 951; 859.6 | 859.6 to 951 | 14.33 | 14.12; 15.16; 13.72 | 13.72 to 15.16 | 2.524 | 2.522; 2.525; 2.526 | 2.522 to 2.526 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | humaneval | 152 | 65/62/59 | 0.4079 | 0.4276; 0.4079; 0.3882 | 0.3882 to 0.4276 | 1788 | 1715; 1785; 1864 | 1715 to 1864 | 737.3 | 735.2; 737.9; 738.7 | 735.2 to 738.7 | 729.8 | 707; 727.4; 755.1 | 707 to 755.1 | 9.324 | 8.894; 9.268; 9.811 | 8.894 to 9.811 | 3.625 | 3.661; 3.618; 3.594 | 3.594 to 3.661 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | mbpp | 360 | 113/111/118 | 0.3167 | 0.3139; 0.3083; 0.3278 | 0.3083 to 0.3278 | 1870 | 1697; 2156; 1757 | 1697 to 2156 | 501.3 | 506.2; 494.4; 503.2 | 494.4 to 506.2 | 813.3 | 631.1; 1072; 736.7 | 631.1 to 1072 | 11.15 | 9.323; 13.81; 10.32 | 9.323 to 13.81 | 3.345 | 2.736; 4.104; 3.194 | 2.736 to 4.104 | 0.001852 | 0; 0.004167; 0.001389 | 0 to 0.004167 |
| baseline | B | combined | 512 | 178/173/177 | 0.3438 | 0.3477; 0.3379; 0.3457 | 0.3379 to 0.3477 | 1840 | 1704; 2023; 1793 | 1704 to 2023 | 584.4 | 589.8; 581.7; 581.7 | 581.7 to 589.8 | 783.4 | 658.8; 948.6; 742.8 | 658.8 to 948.6 | 10.5 | 9.166; 12.18; 10.15 | 9.166 to 12.18 | 3.428 | 3.01; 3.96; 3.313 | 3.01 to 3.96 | 0.001302 | 0; 0.00293; 0.0009766 | 0 to 0.00293 |
| baseline | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 152 | 70/64/67 | 0.4408 | 0.4605; 0.4211; 0.4408 | 0.4211 to 0.4605 | 722.1 | 691; 755.5; 719.9 | 691 to 755.5 | 322.2 | 322.2; 320.9; 323.5 | 320.9 to 323.5 | 281.4 | 269.7; 294.7; 279.7 | 269.7 to 294.7 | 4.828 | 4.628; 5.053; 4.802 | 4.628 to 5.053 | 2.023 | 2.019; 2.04; 2.011 | 2.011 to 2.04 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 360 | 158/158/154 | 0.4352 | 0.4389; 0.4389; 0.4278 | 0.4278 to 0.4389 | 772.4 | 869.3; 764.3; 683.5 | 683.5 to 869.3 | 280.9 | 280.3; 280.5; 281.8 | 280.3 to 281.8 | 330.2 | 430.9; 325.9; 233.8 | 233.8 to 430.9 | 6.056 | 7.068; 5.988; 5.111 | 5.111 to 7.068 | 2.282 | 2.74; 2.274; 1.833 | 1.833 to 2.74 | 0.002778 | 0.005556; 0.002778; 0 | 0 to 0.005556 |
| baseline | B_oracle | combined | 512 | 228/222/221 | 0.4368 | 0.4453; 0.4336; 0.4316 | 0.4316 to 0.4453 | 756.9 | 814.5; 761.7; 694.5 | 694.5 to 814.5 | 293.3 | 293.2; 292.2; 294.4 | 292.2 to 294.4 | 315.3 | 381.4; 316.9; 247.7 | 247.7 to 381.4 | 5.685 | 6.319; 5.719; 5.018 | 5.018 to 6.319 | 2.205 | 2.526; 2.204; 1.885 | 1.885 to 2.526 | 0.001953 | 0.003906; 0.001953; 0 | 0 to 0.003906 |
| few-shot | C0 | humaneval | 152 | 110/107/109 | 0.7149 | 0.7237; 0.7039; 0.7171 | 0.7039 to 0.7237 | 1953 | 1923; 1986; 1949 | 1923 to 1986 | 1376 | 1377; 1376; 1374 | 1374 to 1377 | 190.6 | 182.5; 196.6; 192.7 | 182.5 to 196.6 | 3.075 | 2.987; 3.146; 3.093 | 2.987 to 3.146 | 1.61 | 1.589; 1.613; 1.629 | 1.589 to 1.629 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 360 | 244/239/236 | 0.6657 | 0.6778; 0.6639; 0.6556 | 0.6556 to 0.6778 | 1877 | 1888; 1860; 1884 | 1860 to 1888 | 1219 | 1219; 1219; 1218 | 1218 to 1219 | 182.8 | 224.1; 160.6; 163.6 | 160.6 to 224.1 | 3.116 | 3.536; 2.88; 2.933 | 2.88 to 3.536 | 1.472 | 1.78; 1.314; 1.323 | 1.314 to 1.78 | 0.0009259 | 0.002778; 0; 0 | 0 to 0.002778 |
| few-shot | C0 | combined | 512 | 354/346/345 | 0.6803 | 0.6914; 0.6758; 0.6738 | 0.6738 to 0.6914 | 1901 | 1899; 1899; 1905 | 1899 to 1905 | 1268 | 1268; 1267; 1267 | 1267 to 1268 | 185.2 | 211.2; 171.7; 172.8 | 171.7 to 211.2 | 3.104 | 3.365; 2.962; 2.983 | 2.962 to 3.365 | 1.513 | 1.723; 1.403; 1.414 | 1.403 to 1.723 | 0.000651 | 0.001953; 0; 0 | 0 to 0.001953 |
| few-shot | A | humaneval | 152 | 19/19/20 | 0.1272 | 0.125; 0.125; 0.1316 | 0.125 to 0.1316 | 8970 | 9124; 9121; 8665 | 8665 to 9124 | 1092 | 1093; 1092; 1092 | 1092 to 1093 | 612.8 | 625.2; 621.8; 591.4 | 591.4 to 625.2 | 14.02 | 14.28; 14.2; 13.57 | 13.57 to 14.28 | 2.402 | 2.407; 2.4; 2.4 | 2.4 to 2.407 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 360 | 53/56/57 | 0.1537 | 0.1472; 0.1556; 0.1583 | 0.1472 to 0.1583 | 6763 | 7055; 6680; 6555 | 6555 to 7055 | 1025 | 1024; 1024; 1025 | 1024 to 1025 | 445.7 | 465.3; 443.8; 427.9 | 427.9 to 465.3 | 11.22 | 12.06; 10.92; 10.69 | 10.69 to 12.06 | 2.329 | 2.379; 2.307; 2.299 | 2.299 to 2.379 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | combined | 512 | 72/75/77 | 0.1458 | 0.1406; 0.1465; 0.1504 | 0.1406 to 0.1504 | 7334 | 7601; 7298; 7103 | 7103 to 7601 | 1042 | 1042; 1042; 1042 | 1042 to 1042 | 488.9 | 507.5; 488.9; 470.4 | 470.4 to 507.5 | 11.95 | 12.64; 11.75; 11.44 | 11.44 to 12.64 | 2.35 | 2.387; 2.335; 2.329 | 2.329 to 2.387 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 152 | 100/98/102 | 0.6579 | 0.6579; 0.6447; 0.6711 | 0.6447 to 0.6711 | 3506 | 3505; 3580; 3434 | 3434 to 3580 | 2283 | 2286; 2280; 2284 | 2280 to 2286 | 304.9 | 303.9; 314.7; 296.3 | 296.3 to 314.7 | 5.026 | 5.024; 5.145; 4.909 | 4.909 to 5.145 | 3.292 | 3.285; 3.31; 3.28 | 3.28 to 3.31 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 360 | 218/220/220 | 0.6093 | 0.6056; 0.6111; 0.6111 | 0.6056 to 0.6111 | 3663 | 3661; 3630; 3697 | 3630 to 3697 | 2148 | 2151; 2147; 2146 | 2146 to 2151 | 369.9 | 348.3; 346.6; 414.8 | 346.6 to 414.8 | 5.994 | 5.876; 5.696; 6.409 | 5.696 to 6.409 | 3.609 | 3.51; 3.442; 3.876 | 3.442 to 3.876 | 0.001852 | 0.001389; 0.001389; 0.002778 | 0.001389 to 0.002778 |
| few-shot | B | combined | 512 | 318/318/322 | 0.6237 | 0.6211; 0.6211; 0.6289 | 0.6211 to 0.6289 | 3613 | 3612; 3615; 3613 | 3612 to 3615 | 2190 | 2193; 2188; 2189 | 2188 to 2193 | 349.5 | 334.3; 336.8; 377.2 | 334.3 to 377.2 | 5.689 | 5.608; 5.526; 5.934 | 5.526 to 5.934 | 3.515 | 3.443; 3.403; 3.699 | 3.403 to 3.699 | 0.001302 | 0.0009766; 0.0009766; 0.001953 | 0.0009766 to 0.001953 |
| few-shot | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 152 | 113/113/110 | 0.7368 | 0.7434; 0.7434; 0.7237 | 0.7237 to 0.7434 | 1585 | 1570; 1572; 1612 | 1570 to 1612 | 1154 | 1156; 1157; 1150 | 1150 to 1157 | 169.2 | 167; 169.5; 171 | 167 to 171 | 3.272 | 3.221; 3.245; 3.348 | 3.221 to 3.348 | 2.254 | 2.241; 2.273; 2.247 | 2.241 to 2.273 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 360 | 276/274/272 | 0.7611 | 0.7667; 0.7611; 0.7556 | 0.7556 to 0.7667 | 1615 | 1604; 1555; 1686 | 1555 to 1686 | 1133 | 1132; 1134; 1134 | 1132 to 1134 | 246.6 | 245.4; 186.3; 308.2 | 186.3 to 308.2 | 4.413 | 4.381; 3.799; 5.059 | 3.799 to 5.059 | 2.954 | 2.958; 2.486; 3.417 | 2.486 to 3.417 | 0.005556 | 0.005556; 0.002778; 0.008333 | 0.002778 to 0.008333 |
| few-shot | B_oracle | combined | 512 | 389/387/382 | 0.7539 | 0.7598; 0.7559; 0.7461 | 0.7461 to 0.7598 | 1606 | 1594; 1560; 1665 | 1560 to 1665 | 1139 | 1139; 1141; 1138 | 1138 to 1141 | 224.2 | 222.6; 181.4; 268.6 | 181.4 to 268.6 | 4.083 | 4.044; 3.637; 4.566 | 3.637 to 4.566 | 2.746 | 2.745; 2.423; 3.07 | 2.423 to 3.07 | 0.003906 | 0.003906; 0.001953; 0.005859 | 0.001953 to 0.005859 |
| thinking | C0 | humaneval | 152 | 133/129/134 | 0.8684 | 0.875; 0.8487; 0.8816 | 0.8487 to 0.8816 | 4300 | 4257; 4574; 4070 | 4070 to 4574 | 3330 | 3286; 3546; 3158 | 3158 to 3546 | 3996 | 3956; 4263; 3771 | 3771 to 4263 | 37.36 | 37.03; 39.85; 35.19 | 35.19 to 39.85 | 31.78 | 31.78; 33.23; 30.33 | 30.33 to 33.23 | 0.01316 | 0.01316; 0.01974; 0.006579 | 0.006579 to 0.01974 |
| thinking | C0 | mbpp | 360 | 268/272/277 | 0.7565 | 0.7444; 0.7556; 0.7694 | 0.7444 to 0.7694 | 3660 | 3729; 3718; 3534 | 3534 to 3729 | 2361 | 2328; 2374; 2380 | 2328 to 2380 | 3486 | 3552; 3543; 3363 | 3363 to 3552 | 32.29 | 32.94; 32.83; 31.12 | 31.12 to 32.94 | 23.82 | 23.92; 24.21; 23.34 | 23.34 to 24.21 | 0.006481 | 0.008333; 0.008333; 0.002778 | 0.002778 to 0.008333 |
| thinking | C0 | combined | 512 | 401/401/411 | 0.7897 | 0.7832; 0.7832; 0.8027 | 0.7832 to 0.8027 | 3869 | 3904; 3993; 3709 | 3709 to 3993 | 2677 | 2645; 2751; 2634 | 2634 to 2751 | 3652 | 3686; 3775; 3496 | 3496 to 3775 | 33.94 | 34.3; 35.09; 32.45 | 32.45 to 35.09 | 26.18 | 26.25; 26.88; 25.41 | 25.41 to 26.88 | 0.008464 | 0.009766; 0.01172; 0.003906 | 0.003906 to 0.01172 |
| thinking | A | humaneval | 152 | 19/16/16 | 0.1118 | 0.125; 0.1053; 0.1053 | 0.1053 to 0.125 | 2.536e+04 | 2.158e+04; 2.627e+04; 2.821e+04 | 2.158e+04 to 2.821e+04 | 2365 | 2614; 1927; 2553 | 1927 to 2614 | 2.327e+04 | 1.973e+04; 2.408e+04; 2.602e+04 | 1.973e+04 to 2.602e+04 | 217.8 | 184.4; 224.9; 244.3 | 184.4 to 244.3 | 24.77 | 23.66; 24.31; 26.36 | 23.66 to 26.36 | 0.01096 | 0.006579; 0.006579; 0.01974 | 0.006579 to 0.01974 |
| thinking | A | mbpp | 360 | 55/56/61 | 0.1593 | 0.1528; 0.1556; 0.1694 | 0.1528 to 0.1694 | 1.363e+04 | 1.48e+04; 1.367e+04; 1.243e+04 | 1.243e+04 to 1.48e+04 | 1912 | 2052; 1779; 1904 | 1779 to 2052 | 1.276e+04 | 1.389e+04; 1.277e+04; 1.161e+04 | 1.161e+04 to 1.389e+04 | 119.4 | 130.8; 119.1; 108.4 | 108.4 to 130.8 | 19.58 | 20.6; 19.15; 18.99 | 18.99 to 20.6 | 0.001852 | 0.002778; 0.002778; 0 | 0 to 0.002778 |
| thinking | A | combined | 512 | 74/72/77 | 0.1452 | 0.1445; 0.1406; 0.1504 | 0.1406 to 0.1504 | 1.624e+04 | 1.654e+04; 1.647e+04; 1.571e+04 | 1.571e+04 to 1.654e+04 | 2016 | 2196; 1812; 2039 | 1812 to 2196 | 1.509e+04 | 1.539e+04; 1.528e+04; 1.46e+04 | 1.46e+04 to 1.539e+04 | 141.2 | 144.5; 142.6; 136.6 | 136.6 to 144.5 | 21.12 | 21.51; 20.68; 21.17 | 20.68 to 21.51 | 0.004557 | 0.003906; 0.003906; 0.005859 | 0.003906 to 0.005859 |
| thinking | B | humaneval | 152 | 114/111/109 | 0.7325 | 0.75; 0.7303; 0.7171 | 0.7171 to 0.75 | 7653 | 7008; 7748; 8203 | 7008 to 8203 | 5173 | 4810; 5228; 5481 | 4810 to 5481 | 7075 | 6444; 7167; 7615 | 6444 to 7615 | 65.19 | 59.07; 65.95; 70.56 | 59.07 to 70.56 | 47.67 | 44.28; 48.13; 50.61 | 44.28 to 50.61 | 0.007737 | 0.0033; 0.0033; 0.01661 | 0.0033 to 0.01661 |
| thinking | B | mbpp | 360 | 201/201/209 | 0.5657 | 0.5583; 0.5583; 0.5806 | 0.5583 to 0.5806 | 8338 | 8617; 8385; 8011 | 8011 to 8617 | 4543 | 4639; 4559; 4431 | 4431 to 4639 | 7763 | 8035; 7801; 7452 | 7452 to 8035 | 71.33 | 74.11; 71.52; 68.35 | 68.35 to 74.11 | 40.26 | 41.3; 39.86; 39.61 | 39.61 to 41.3 | 0.001391 | 0.002782; 0.001391; 0 | 0 to 0.002782 |
| thinking | B | combined | 512 | 315/312/318 | 0.6152 | 0.6152; 0.6094; 0.6211 | 0.6094 to 0.6211 | 8090 | 8035; 8158; 8077 | 8035 to 8158 | 4763 | 4701; 4797; 4791 | 4701 to 4797 | 7514 | 7459; 7575; 7508 | 7459 to 7575 | 69.1 | 68.67; 69.54; 69.11 | 68.67 to 69.54 | 42.46 | 42.19; 42.31; 42.88 | 42.19 to 42.88 | 0.003263 | 0.002935; 0.001957; 0.004897 | 0.001957 to 0.004897 |
| thinking | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 152 | 116/107/111 | 0.7325 | 0.7632; 0.7039; 0.7303 | 0.7039 to 0.7632 | 4143 | 3946; 4306; 4176 | 3946 to 4306 | 3091 | 3084; 2981; 3207 | 2981 to 3207 | 3883 | 3697; 4036; 3916 | 3697 to 4036 | 36.24 | 34.46; 37.63; 36.62 | 34.46 to 37.63 | 26.3 | 26.11; 26.28; 26.5 | 26.11 to 26.5 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 360 | 223/228/244 | 0.6435 | 0.6194; 0.6333; 0.6778 | 0.6194 to 0.6778 | 4237 | 4209; 4326; 4176 | 4176 to 4326 | 2752 | 2653; 2696; 2906 | 2653 to 2906 | 3944 | 3905; 4028; 3898 | 3898 to 4028 | 37.31 | 36.91; 38.17; 36.84 | 36.84 to 38.17 | 23.62 | 22.5; 23.8; 24.57 | 22.5 to 24.57 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| thinking | B_oracle | combined | 512 | 339/335/355 | 0.6699 | 0.6621; 0.6543; 0.6934 | 0.6543 to 0.6934 | 4205 | 4119; 4319; 4176 | 4119 to 4319 | 2863 | 2801; 2787; 3001 | 2787 to 3001 | 3923 | 3834; 4031; 3903 | 3834 to 4031 | 36.95 | 36.07; 38; 36.77 | 36.07 to 38 | 24.41 | 23.57; 24.53; 25.14 | 23.57 to 25.14 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |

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
| baseline | A | 71.81 | 1543 | 596.8 | 178.7 | 527.6 | 22.31 | 0.04675 | 1.005 | 0.3886 | 0.1164 | 0.3435 | 0.01452 |
| baseline | B | 147.8 | 3590 | 596.8 | 0 | 1201 | 32.11 | 0.09624 | 2.337 | 0.3886 | 0 | 0.7817 | 0.02091 |
| baseline | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
| baseline | B_oracle | 76.57 | 1873 | 601.9 | 0 | 1268 | 32.95 | 0.04985 | 1.219 | 0.3918 | 0 | 0.8255 | 0.02145 |
| few-shot | C0 | 411.9 | 1706 | 0 | 0 | 1127 | 83.17 | 0.2682 | 1.111 | 0 | 0 | 0.7338 | 0.05415 |
| few-shot | A | 351.5 | 940.1 | 630.3 | 178.7 | 572.1 | 74.87 | 0.2288 | 0.6121 | 0.4103 | 0.1164 | 0.3725 | 0.04874 |
| few-shot | B | 715.2 | 2998 | 630.3 | 0 | 1108 | 68.75 | 0.4656 | 1.952 | 0.4103 | 0 | 0.7215 | 0.04476 |
| few-shot | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
| few-shot | B_oracle | 365.4 | 2408 | 601.9 | 0 | 1349 | 37.42 | 0.2379 | 1.568 | 0.3918 | 0 | 0.8785 | 0.02436 |
| thinking | C0 | 71.51 | 3.994e+04 | 0 | 0 | 1142 | 50.56 | 0.04655 | 26 | 0 | 0 | 0.7436 | 0.03292 |
| thinking | A | 70.57 | 3.008e+04 | 623.3 | 177.9 | 532.4 | 69.99 | 0.04594 | 19.58 | 0.4058 | 0.1158 | 0.3466 | 0.04556 |
| thinking | B | 145.7 | 6.331e+04 | 623.3 | 0 | 1219 | 45.7 | 0.09488 | 41.22 | 0.4058 | 0 | 0.7935 | 0.02975 |
| thinking | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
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
| A | baseline | 793 | 5 | 788 | 0 |
| A | few-shot | 733 | 8 | 725 | 0 |
| A | thinking | 760 | 5 | 755 | 0 |
| A_oracle | - | 729 | 6 | 723 | 0 |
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
| baseline | A | True | True | 204 | 50759 |
| baseline | A | True | False | 990 | 293679 |
| baseline | A | False | False | 342 | 100751 |
| baseline | B | True | True | 521 | 304709 |
| baseline | B | True | False | 673 | 403745 |
| baseline | B | False | True | 7 | 3874 |
| baseline | B | False | False | 335 | 258163 |
| few-shot | A | True | True | 224 | 233433 |
| few-shot | A | True | False | 918 | 980200 |
| few-shot | A | False | False | 394 | 427926 |
| few-shot | B | True | True | 941 | 2059967 |
| few-shot | B | True | False | 201 | 479291 |
| few-shot | B | False | True | 17 | 38158 |
| few-shot | B | False | False | 377 | 884268 |
| thinking | A | True | True | 223 | 450006 |
| thinking | A | True | False | 1095 | 2335459 |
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

A and B against C0; B against A; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0.08772 | 0.7412 | -0.6535 | -0.7215 | -0.5789 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | 4649 | 715.6 | 3933 | 2303 | 8050 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | 1963 | 354.4 | 1608 | 913.5 | 3360 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | 26.85 | 4.079 | 22.78 | 13.42 | 46.11 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.1519 | 0.6704 | -0.5185 | -0.5704 | -0.4657 | 360 | 55/51/58 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1586 | 413.4 | 1173 | 848.9 | 1629 | 360 | 55/51/58 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 641.3 | 210.5 | 430.8 | 291.3 | 617.1 | 360 | 55/51/58 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 11.28 | 2.935 | 8.347 | 6.069 | 11.48 | 360 | 55/51/58 | 236/242/246 | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.1328 | 0.6914 | -0.5586 | -0.6035 | -0.5169 | 512 | 69/64/71 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 2186 | 509.7 | 1677 | 1287 | 2271 | 512 | 69/64/71 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 900.3 | 256.4 | 643.9 | 476.1 | 897.8 | 512 | 69/64/71 | 349/352/361 | 0 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 14.33 | 3.3 | 11.03 | 8.555 | 14.86 | 512 | 69/64/71 | 349/352/361 | 0 |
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
| baseline: B vs A | humaneval | pass@1 | baseline/B | baseline/A | 0.4079 | 0.08772 | 0.3202 | 0.2346 | 0.3991 | 152 | 65/62/59 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | tokens per correct | baseline/B | baseline/A | 1788 | 4649 | -2861 | -6937 | -1207 | 152 | 65/62/59 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | generated tokens per correct | baseline/B | baseline/A | 729.8 | 1963 | -1233 | -2955 | -539.5 | 152 | 65/62/59 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | seconds per correct | baseline/B | baseline/A | 9.324 | 26.85 | -17.53 | -40.68 | -8.203 | 152 | 65/62/59 | 14/13/13 | 0 |
| baseline: B vs A | mbpp | pass@1 | baseline/B | baseline/A | 0.3167 | 0.1519 | 0.1648 | 0.1167 | 0.212 | 360 | 113/111/118 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | tokens per correct | baseline/B | baseline/A | 1870 | 1586 | 283.9 | -173.6 | 705.8 | 360 | 113/111/118 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | generated tokens per correct | baseline/B | baseline/A | 813.3 | 641.3 | 172 | -67.85 | 446.8 | 360 | 113/111/118 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | seconds per correct | baseline/B | baseline/A | 11.15 | 11.28 | -0.1326 | -3.455 | 3.132 | 360 | 113/111/118 | 55/51/58 | 0 |
| baseline: B vs A | combined | pass@1 | baseline/B | baseline/A | 0.3438 | 0.1328 | 0.2109 | 0.1706 | 0.2507 | 512 | 178/173/177 | 69/64/71 | 0 |
| baseline: B vs A | combined | tokens per correct | baseline/B | baseline/A | 1840 | 2186 | -346.7 | -927.1 | 68.99 | 512 | 178/173/177 | 69/64/71 | 0 |
| baseline: B vs A | combined | generated tokens per correct | baseline/B | baseline/A | 783.4 | 900.3 | -116.9 | -382.1 | 92.87 | 512 | 178/173/177 | 69/64/71 | 0 |
| baseline: B vs A | combined | seconds per correct | baseline/B | baseline/A | 10.5 | 14.33 | -3.834 | -7.616 | -1.105 | 512 | 178/173/177 | 69/64/71 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1184 | 0.4408 | -0.3224 | -0.4145 | -0.2325 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 722.1 | -722.1 | -877.6 | -613.8 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 281.4 | -281.4 | -346.6 | -234.2 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | 7.06 | 4.828 | 2.232 | -0.08744 | 7.063 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2278 | 0.4352 | -0.2074 | -0.262 | -0.1509 | 360 | 82/82/82 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 772.4 | -772.4 | -991.2 | -629.1 | 360 | 82/82/82 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 330.2 | -330.2 | -524.9 | -213.7 | 360 | 82/82/82 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.763 | 6.056 | -2.293 | -4.355 | -0.8814 | 360 | 82/82/82 | 158/158/154 | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1953 | 0.4368 | -0.2415 | -0.2858 | -0.1959 | 512 | 100/100/100 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 756.9 | -756.9 | -915.2 | -647.2 | 512 | 100/100/100 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 315.3 | -315.3 | -449.4 | -230.4 | 512 | 100/100/100 | 228/222/221 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 4.357 | 5.685 | -1.329 | -2.778 | -0.143 | 512 | 100/100/100 | 228/222/221 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.1272 | 0.7149 | -0.5877 | -0.6601 | -0.511 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 8970 | 1953 | 7017 | 4283 | 1.257e+04 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 612.8 | 190.6 | 422.2 | 234.7 | 817.3 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 14.02 | 3.075 | 10.94 | 6.789 | 19.38 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.1537 | 0.6657 | -0.512 | -0.5648 | -0.4611 | 360 | 53/56/57 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 6763 | 1877 | 4886 | 3554 | 6782 | 360 | 53/56/57 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 445.7 | 182.8 | 262.9 | 160.9 | 396.2 | 360 | 53/56/57 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 11.22 | 3.116 | 8.108 | 5.876 | 11.33 | 360 | 53/56/57 | 244/239/236 | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1458 | 0.6803 | -0.5345 | -0.5794 | -0.4928 | 512 | 72/75/77 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 7334 | 1901 | 5433 | 4206 | 7261 | 512 | 72/75/77 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 488.9 | 185.2 | 303.7 | 213.4 | 430.9 | 512 | 72/75/77 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 11.95 | 3.104 | 8.842 | 6.822 | 11.84 | 512 | 72/75/77 | 354/346/345 | 0 |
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
| few-shot: B vs A | humaneval | pass@1 | few-shot/B | few-shot/A | 0.6579 | 0.1272 | 0.5307 | 0.4496 | 0.6075 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | tokens per correct | few-shot/B | few-shot/A | 3506 | 8970 | -5464 | -1.093e+04 | -2800 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | generated tokens per correct | few-shot/B | few-shot/A | 304.9 | 612.8 | -307.9 | -695.7 | -127 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | seconds per correct | few-shot/B | few-shot/A | 5.026 | 14.02 | -8.991 | -17.38 | -4.848 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | mbpp | pass@1 | few-shot/B | few-shot/A | 0.6093 | 0.1537 | 0.4556 | 0.4037 | 0.5056 | 360 | 218/220/220 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | tokens per correct | few-shot/B | few-shot/A | 3663 | 6763 | -3100 | -4978 | -1806 | 360 | 218/220/220 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | generated tokens per correct | few-shot/B | few-shot/A | 369.9 | 445.7 | -75.77 | -243.2 | 112.5 | 360 | 218/220/220 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | seconds per correct | few-shot/B | few-shot/A | 5.994 | 11.22 | -5.23 | -8.42 | -2.631 | 360 | 218/220/220 | 53/56/57 | 0 |
| few-shot: B vs A | combined | pass@1 | few-shot/B | few-shot/A | 0.6237 | 0.1458 | 0.4779 | 0.4375 | 0.5202 | 512 | 318/318/322 | 72/75/77 | 0 |
| few-shot: B vs A | combined | tokens per correct | few-shot/B | few-shot/A | 3613 | 7334 | -3721 | -5580 | -2545 | 512 | 318/318/322 | 72/75/77 | 0 |
| few-shot: B vs A | combined | generated tokens per correct | few-shot/B | few-shot/A | 349.5 | 488.9 | -139.5 | -279.6 | -10.15 | 512 | 318/318/322 | 72/75/77 | 0 |
| few-shot: B vs A | combined | seconds per correct | few-shot/B | few-shot/A | 5.689 | 11.95 | -6.256 | -9.312 | -4.119 | 512 | 318/318/322 | 72/75/77 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1184 | 0.7368 | -0.6184 | -0.6996 | -0.5329 | 152 | 18/18/18 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1585 | -1585 | -1759 | -1449 | 152 | 18/18/18 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 169.2 | -169.2 | -194.1 | -148.2 | 152 | 18/18/18 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 7.06 | 3.272 | 3.789 | 1.679 | 8.618 | 152 | 18/18/18 | 113/113/110 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2278 | 0.7611 | -0.5333 | -0.5843 | -0.4805 | 360 | 82/82/82 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1615 | -1615 | -1817 | -1466 | 360 | 82/82/82 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 246.6 | -246.6 | -411.5 | -127.9 | 360 | 82/82/82 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.763 | 4.413 | -0.6499 | -2.416 | 0.7301 | 360 | 82/82/82 | 276/274/272 | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1953 | 0.7539 | -0.5586 | -0.6029 | -0.5163 | 512 | 100/100/100 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1606 | -1606 | -1751 | -1485 | 512 | 100/100/100 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 224.2 | -224.2 | -343 | -138.4 | 512 | 100/100/100 | 389/387/382 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 4.357 | 4.083 | 0.274 | -1.104 | 1.5 | 512 | 100/100/100 | 389/387/382 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.1118 | 0.8684 | -0.7566 | -0.8136 | -0.693 | 152 | 19/16/16 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 2.536e+04 | 4300 | 2.106e+04 | 1.329e+04 | 3.826e+04 | 152 | 19/16/16 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 2.327e+04 | 3996 | 1.928e+04 | 1.205e+04 | 3.529e+04 | 152 | 19/16/16 | 133/129/134 | 0 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 217.8 | 37.36 | 180.5 | 112.4 | 332 | 152 | 19/16/16 | 133/129/134 | 0 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1593 | 0.7565 | -0.5972 | -0.6426 | -0.55 | 360 | 55/56/61 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 1.363e+04 | 3660 | 9972 | 7346 | 1.396e+04 | 360 | 55/56/61 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.276e+04 | 3486 | 9272 | 6794 | 1.297e+04 | 360 | 55/56/61 | 268/272/277 | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 119.4 | 32.29 | 87.11 | 64.01 | 121.8 | 360 | 55/56/61 | 268/272/277 | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1452 | 0.7897 | -0.6445 | -0.6823 | -0.6087 | 512 | 74/72/77 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.624e+04 | 3869 | 1.237e+04 | 9616 | 1.626e+04 | 512 | 74/72/77 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.509e+04 | 3652 | 1.144e+04 | 8853 | 1.507e+04 | 512 | 74/72/77 | 401/401/411 | 0 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 141.2 | 33.94 | 107.3 | 83.15 | 141 | 512 | 74/72/77 | 401/401/411 | 0 |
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
| thinking: B vs A | humaneval | pass@1 | thinking/B | thinking/A | 0.7325 | 0.1118 | 0.6206 | 0.5461 | 0.6864 | 152 | 114/111/109 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | tokens per correct | thinking/B | thinking/A | 7653 | 2.536e+04 | -1.77e+04 | -3.479e+04 | -9987 | 152 | 114/111/109 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | generated tokens per correct | thinking/B | thinking/A | 7075 | 2.327e+04 | -1.62e+04 | -3.206e+04 | -9115 | 152 | 114/111/109 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | seconds per correct | thinking/B | thinking/A | 65.19 | 217.8 | -152.7 | -302.2 | -86.54 | 152 | 114/111/109 | 19/16/16 | 0 |
| thinking: B vs A | mbpp | pass@1 | thinking/B | thinking/A | 0.5657 | 0.1593 | 0.4065 | 0.3565 | 0.4556 | 360 | 201/201/209 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | tokens per correct | thinking/B | thinking/A | 8338 | 1.363e+04 | -5295 | -9050 | -2843 | 360 | 201/201/209 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | generated tokens per correct | thinking/B | thinking/A | 7763 | 1.276e+04 | -4995 | -8485 | -2702 | 360 | 201/201/209 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | seconds per correct | thinking/B | thinking/A | 71.33 | 119.4 | -48.08 | -80.69 | -26.72 | 360 | 201/201/209 | 55/56/61 | 0 |
| thinking: B vs A | combined | pass@1 | thinking/B | thinking/A | 0.6152 | 0.1452 | 0.4701 | 0.4303 | 0.5117 | 512 | 315/312/318 | 74/72/77 | 0 |
| thinking: B vs A | combined | tokens per correct | thinking/B | thinking/A | 8090 | 1.624e+04 | -8150 | -1.188e+04 | -5512 | 512 | 315/312/318 | 74/72/77 | 0 |
| thinking: B vs A | combined | generated tokens per correct | thinking/B | thinking/A | 7514 | 1.509e+04 | -7578 | -1.106e+04 | -5130 | 512 | 315/312/318 | 74/72/77 | 0 |
| thinking: B vs A | combined | seconds per correct | thinking/B | thinking/A | 69.1 | 141.2 | -72.14 | -104.7 | -49.2 | 512 | 315/312/318 | 74/72/77 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1184 | 0.7325 | -0.614 | -0.693 | -0.5307 | 152 | 18/18/18 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4143 | -4143 | -4688 | -3683 | 152 | 18/18/18 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3883 | -3883 | -4399 | -3440 | 152 | 18/18/18 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | 7.06 | 36.24 | -29.18 | -34.25 | -23.08 | 152 | 18/18/18 | 116/107/111 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2278 | 0.6435 | -0.4157 | -0.4722 | -0.3546 | 360 | 82/82/82 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4237 | -4237 | -4672 | -3844 | 360 | 82/82/82 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3944 | -3944 | -4362 | -3566 | 360 | 82/82/82 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.763 | 37.31 | -33.54 | -37.38 | -30.07 | 360 | 82/82/82 | 223/228/244 | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1953 | 0.6699 | -0.4746 | -0.5202 | -0.4271 | 512 | 100/100/100 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4205 | -4205 | -4530 | -3902 | 512 | 100/100/100 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3923 | -3923 | -4239 | -3633 | 512 | 100/100/100 | 339/335/355 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 4.357 | 36.95 | -32.59 | -35.43 | -29.92 | 512 | 100/100/100 | 339/335/355 | 0 |

## RQ3: thinking and few-shot against baseline and each other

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
| C0: thinking vs few-shot | humaneval | pass@1 | thinking/C0 | few-shot/C0 | 0.8684 | 0.7149 | 0.1535 | 0.08991 | 0.2237 | 152 | 133/129/134 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | tokens per correct | thinking/C0 | few-shot/C0 | 4300 | 1953 | 2347 | 1847 | 2893 | 152 | 133/129/134 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | generated tokens per correct | thinking/C0 | few-shot/C0 | 3996 | 190.6 | 3806 | 3290 | 4412 | 152 | 133/129/134 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | seconds per correct | thinking/C0 | few-shot/C0 | 37.36 | 3.075 | 34.28 | 29.32 | 40.29 | 152 | 133/129/134 | 110/107/109 | 0 |
| C0: thinking vs few-shot | mbpp | pass@1 | thinking/C0 | few-shot/C0 | 0.7565 | 0.6657 | 0.09074 | 0.05553 | 0.1241 | 360 | 268/272/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | tokens per correct | thinking/C0 | few-shot/C0 | 3660 | 1877 | 1783 | 1467 | 2140 | 360 | 268/272/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | generated tokens per correct | thinking/C0 | few-shot/C0 | 3486 | 182.8 | 3303 | 2963 | 3707 | 360 | 268/272/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | seconds per correct | thinking/C0 | few-shot/C0 | 32.29 | 3.116 | 29.18 | 25.98 | 33 | 360 | 268/272/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | combined | pass@1 | thinking/C0 | few-shot/C0 | 0.7897 | 0.6803 | 0.1094 | 0.07747 | 0.1419 | 512 | 401/401/411 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | tokens per correct | thinking/C0 | few-shot/C0 | 3869 | 1901 | 1968 | 1702 | 2253 | 512 | 401/401/411 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | generated tokens per correct | thinking/C0 | few-shot/C0 | 3652 | 185.2 | 3467 | 3162 | 3790 | 512 | 401/401/411 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | seconds per correct | thinking/C0 | few-shot/C0 | 33.94 | 3.104 | 30.84 | 27.98 | 33.81 | 512 | 401/401/411 | 354/346/345 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.1272 | 0.08772 | 0.03947 | 0.004386 | 0.07895 | 152 | 19/19/20 | 14/13/13 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 8970 | 4649 | 4321 | 1866 | 7847 | 152 | 19/19/20 | 14/13/13 | 0 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 612.8 | 1963 | -1350 | -2812 | -769.4 | 152 | 19/19/20 | 14/13/13 | 0 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 14.02 | 26.85 | -12.84 | -31.75 | -5.585 | 152 | 19/19/20 | 14/13/13 | 0 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.1537 | 0.1519 | 0.001852 | -0.01852 | 0.02225 | 360 | 53/56/57 | 55/51/58 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 6763 | 1586 | 5177 | 4095 | 6735 | 360 | 53/56/57 | 55/51/58 | 0 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 445.7 | 641.3 | -195.6 | -306.6 | -117.3 | 360 | 53/56/57 | 55/51/58 | 0 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 11.22 | 11.28 | -0.05798 | -1.753 | 1.611 | 360 | 53/56/57 | 55/51/58 | 0 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.1458 | 0.1328 | 0.01302 | -0.005208 | 0.0319 | 512 | 72/75/77 | 69/64/71 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 7334 | 2186 | 5148 | 4171 | 6592 | 512 | 72/75/77 | 69/64/71 | 0 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 488.9 | 900.3 | -411.4 | -584 | -297.4 | 512 | 72/75/77 | 69/64/71 | 0 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 11.95 | 14.33 | -2.387 | -4.653 | -0.5659 | 512 | 72/75/77 | 69/64/71 | 0 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.1118 | 0.08772 | 0.02412 | -0.01754 | 0.06579 | 152 | 19/16/16 | 14/13/13 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 2.536e+04 | 4649 | 2.071e+04 | 1.352e+04 | 3.65e+04 | 152 | 19/16/16 | 14/13/13 | 0 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 2.327e+04 | 1963 | 2.131e+04 | 1.436e+04 | 3.673e+04 | 152 | 19/16/16 | 14/13/13 | 0 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 217.8 | 26.85 | 191 | 126.7 | 332.7 | 152 | 19/16/16 | 14/13/13 | 0 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.1593 | 0.1519 | 0.007407 | -0.01852 | 0.03241 | 360 | 55/56/61 | 55/51/58 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 1.363e+04 | 1586 | 1.205e+04 | 9494 | 1.576e+04 | 360 | 55/56/61 | 55/51/58 | 0 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 1.276e+04 | 641.3 | 1.212e+04 | 9601 | 1.578e+04 | 360 | 55/56/61 | 55/51/58 | 0 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 119.4 | 11.28 | 108.1 | 85.48 | 141.8 | 360 | 55/56/61 | 55/51/58 | 0 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.1452 | 0.1328 | 0.01237 | -0.009115 | 0.03516 | 512 | 74/72/77 | 69/64/71 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 1.624e+04 | 2186 | 1.405e+04 | 1.141e+04 | 1.772e+04 | 512 | 74/72/77 | 69/64/71 | 0 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 1.509e+04 | 900.3 | 1.419e+04 | 1.158e+04 | 1.776e+04 | 512 | 74/72/77 | 69/64/71 | 0 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 141.2 | 14.33 | 126.9 | 103 | 159.4 | 512 | 74/72/77 | 69/64/71 | 0 |
| A: thinking vs few-shot | humaneval | pass@1 | thinking/A | few-shot/A | 0.1118 | 0.1272 | -0.01535 | -0.05921 | 0.02851 | 152 | 19/16/16 | 19/19/20 | 0 |
| A: thinking vs few-shot | humaneval | tokens per correct | thinking/A | few-shot/A | 2.536e+04 | 8970 | 1.639e+04 | 9477 | 3.165e+04 | 152 | 19/16/16 | 19/19/20 | 0 |
| A: thinking vs few-shot | humaneval | generated tokens per correct | thinking/A | few-shot/A | 2.327e+04 | 612.8 | 2.266e+04 | 1.527e+04 | 3.869e+04 | 152 | 19/16/16 | 19/19/20 | 0 |
| A: thinking vs few-shot | humaneval | seconds per correct | thinking/A | few-shot/A | 217.8 | 14.02 | 203.8 | 135.9 | 353.4 | 152 | 19/16/16 | 19/19/20 | 0 |
| A: thinking vs few-shot | mbpp | pass@1 | thinking/A | few-shot/A | 0.1593 | 0.1537 | 0.005556 | -0.02222 | 0.03333 | 360 | 55/56/61 | 53/56/57 | 0 |
| A: thinking vs few-shot | mbpp | tokens per correct | thinking/A | few-shot/A | 1.363e+04 | 6763 | 6869 | 4739 | 9899 | 360 | 55/56/61 | 53/56/57 | 0 |
| A: thinking vs few-shot | mbpp | generated tokens per correct | thinking/A | few-shot/A | 1.276e+04 | 445.7 | 1.231e+04 | 9764 | 1.6e+04 | 360 | 55/56/61 | 53/56/57 | 0 |
| A: thinking vs few-shot | mbpp | seconds per correct | thinking/A | few-shot/A | 119.4 | 11.22 | 108.2 | 85.57 | 142 | 360 | 55/56/61 | 53/56/57 | 0 |
| A: thinking vs few-shot | combined | pass@1 | thinking/A | few-shot/A | 0.1452 | 0.1458 | -0.000651 | -0.02539 | 0.02345 | 512 | 74/72/77 | 72/75/77 | 0 |
| A: thinking vs few-shot | combined | tokens per correct | thinking/A | few-shot/A | 1.624e+04 | 7334 | 8906 | 6522 | 1.21e+04 | 512 | 74/72/77 | 72/75/77 | 0 |
| A: thinking vs few-shot | combined | generated tokens per correct | thinking/A | few-shot/A | 1.509e+04 | 488.9 | 1.46e+04 | 1.195e+04 | 1.827e+04 | 512 | 74/72/77 | 72/75/77 | 0 |
| A: thinking vs few-shot | combined | seconds per correct | thinking/A | few-shot/A | 141.2 | 11.95 | 129.3 | 105.3 | 162 | 512 | 74/72/77 | 72/75/77 | 0 |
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
| B: thinking vs few-shot | humaneval | pass@1 | thinking/B | few-shot/B | 0.7325 | 0.6579 | 0.07456 | 1.082e-16 | 0.1513 | 152 | 114/111/109 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | tokens per correct | thinking/B | few-shot/B | 7653 | 3506 | 4147 | 3356 | 5088 | 152 | 114/111/109 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B | few-shot/B | 7075 | 304.9 | 6770 | 5959 | 7795 | 152 | 114/111/109 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | seconds per correct | thinking/B | few-shot/B | 65.19 | 5.026 | 60.17 | 52.61 | 69.89 | 152 | 114/111/109 | 100/98/102 | 0 |
| B: thinking vs few-shot | mbpp | pass@1 | thinking/B | few-shot/B | 0.5657 | 0.6093 | -0.04352 | -0.09907 | 0.01113 | 360 | 201/201/209 | 218/220/220 | 0 |
| B: thinking vs few-shot | mbpp | tokens per correct | thinking/B | few-shot/B | 8338 | 3663 | 4675 | 3949 | 5536 | 360 | 201/201/209 | 218/220/220 | 0 |
| B: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B | few-shot/B | 7763 | 369.9 | 7393 | 6636 | 8303 | 360 | 201/201/209 | 218/220/220 | 0 |
| B: thinking vs few-shot | mbpp | seconds per correct | thinking/B | few-shot/B | 71.33 | 5.994 | 65.33 | 58.37 | 73.61 | 360 | 201/201/209 | 218/220/220 | 0 |
| B: thinking vs few-shot | combined | pass@1 | thinking/B | few-shot/B | 0.6152 | 0.6237 | -0.008464 | -0.05469 | 0.03451 | 512 | 315/312/318 | 318/318/322 | 0 |
| B: thinking vs few-shot | combined | tokens per correct | thinking/B | few-shot/B | 8090 | 3613 | 4477 | 3916 | 5093 | 512 | 315/312/318 | 318/318/322 | 0 |
| B: thinking vs few-shot | combined | generated tokens per correct | thinking/B | few-shot/B | 7514 | 349.5 | 7165 | 6562 | 7794 | 512 | 315/312/318 | 318/318/322 | 0 |
| B: thinking vs few-shot | combined | seconds per correct | thinking/B | few-shot/B | 69.1 | 5.689 | 63.41 | 57.79 | 69.18 | 512 | 315/312/318 | 318/318/322 | 0 |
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
| B_oracle: thinking vs few-shot | humaneval | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.7325 | 0.7368 | -0.004386 | -0.08553 | 0.07675 | 152 | 116/107/111 | 113/113/110 | 0 |
| B_oracle: thinking vs few-shot | humaneval | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 4143 | 1585 | 2558 | 2138 | 3052 | 152 | 116/107/111 | 113/113/110 | 0 |
| B_oracle: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3883 | 169.2 | 3714 | 3283 | 4216 | 152 | 116/107/111 | 113/113/110 | 0 |
| B_oracle: thinking vs few-shot | humaneval | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 36.24 | 3.272 | 32.97 | 29.01 | 37.67 | 152 | 116/107/111 | 113/113/110 | 0 |
| B_oracle: thinking vs few-shot | mbpp | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.6435 | 0.7611 | -0.1176 | -0.1648 | -0.0713 | 360 | 223/228/244 | 276/274/272 | 0 |
| B_oracle: thinking vs few-shot | mbpp | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 4237 | 1615 | 2622 | 2236 | 3043 | 360 | 223/228/244 | 276/274/272 | 0 |
| B_oracle: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3944 | 246.6 | 3697 | 3307 | 4125 | 360 | 223/228/244 | 276/274/272 | 0 |
| B_oracle: thinking vs few-shot | mbpp | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 37.31 | 4.413 | 32.89 | 29.22 | 36.96 | 360 | 223/228/244 | 276/274/272 | 0 |
| B_oracle: thinking vs few-shot | combined | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.6699 | 0.7539 | -0.08398 | -0.1257 | -0.041 | 512 | 339/335/355 | 389/387/382 | 0 |
| B_oracle: thinking vs few-shot | combined | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 4205 | 1606 | 2598 | 2309 | 2905 | 512 | 339/335/355 | 389/387/382 | 0 |
| B_oracle: thinking vs few-shot | combined | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3923 | 224.2 | 3698 | 3407 | 4012 | 512 | 339/335/355 | 389/387/382 | 0 |
| B_oracle: thinking vs few-shot | combined | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 36.95 | 4.083 | 32.86 | 30.07 | 35.84 | 512 | 339/335/355 | 389/387/382 | 0 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0.1953 |  | 0 |  |  | 512 | 100/100/100 |  |  |

## A_oracle determinism across runs

Annotated code, py2many output and outcome should not vary.

| field | tasks compared (two or more runs) | tasks that differ | differing tasks |
|---|---|---|---|
| annotated code | 512 | 0 |  |
| py2many output | 512 | 4 | HumanEval_106_f; mbpp_463_max_subarray_product; mbpp_576_is_Sub_Array; mbpp_622_get_median |
| outcome | 512 | 1 | mbpp_463_max_subarray_product |

## Simulated lower generation caps

Calls longer than the cap are cut there and fail; cost is recharged at the call's own decode rate.

| cap | configuration | condition | pass@1 | solved per run | tokens per correct (total) | tokens per correct (generated) | seconds per correct | truncation rate |
|---|---|---|---|---|---|---|---|---|
| 2048 | baseline | C0 | 0.6914 | 349/352/361 | 496.1 | 242.8 | 3.163 | 0.000651 |
| 2048 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 2048 | baseline | B | 0.3438 | 178/173/177 | 1730 | 673.5 | 9.382 | 0.001302 |
| 2048 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | baseline | B_oracle | 0.4368 | 228/222/221 | 693.5 | 251.9 | 5.039 | 0.001953 |
| 2048 | few-shot | C0 | 0.6803 | 354/346/345 | 1887 | 171.7 | 2.964 | 0.000651 |
| 2048 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 2048 | few-shot | B | 0.6237 | 318/318/322 | 3554 | 289.7 | 5.072 | 0.001302 |
| 2048 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1532 | 149.8 | 3.313 | 0.003906 |
| 2048 | thinking | C0 | 0.431 | 227/208/227 | 4262 | 3865 | 35.11 | 0.5091 |
| 2048 | thinking | A | 0.1035 | 49/53/57 | 1.559e+04 | 1.397e+04 | 128.4 | 0.3385 |
| 2048 | thinking | B | 0.2578 | 126/131/139 | 1.049e+04 | 9394 | 84.88 | 0.3429 |
| 2048 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | thinking | B_oracle | 0.2982 | 148/156/154 | 6153 | 5519 | 51.5 | 0.5182 |
| 4096 | baseline | C0 | 0.6914 | 349/352/361 | 498 | 244.8 | 3.182 | 0.000651 |
| 4096 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 4096 | baseline | B | 0.3438 | 178/173/177 | 1746 | 689.2 | 9.542 | 0.001302 |
| 4096 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | baseline | B_oracle | 0.4368 | 228/222/221 | 702.6 | 261 | 5.131 | 0.001953 |
| 4096 | few-shot | C0 | 0.6803 | 354/346/345 | 1889 | 173.7 | 2.984 | 0.000651 |
| 4096 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 4096 | few-shot | B | 0.6237 | 318/318/322 | 3562 | 298.3 | 5.161 | 0.001302 |
| 4096 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1542 | 160.4 | 3.423 | 0.003906 |
| 4096 | thinking | C0 | 0.6673 | 337/337/351 | 3755 | 3499 | 32.1 | 0.2038 |
| 4096 | thinking | A | 0.1341 | 69/69/68 | 1.514e+04 | 1.39e+04 | 128.8 | 0.1172 |
| 4096 | thinking | B | 0.5026 | 269/253/250 | 8016 | 7364 | 67.11 | 0.1148 |
| 4096 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | thinking | B_oracle | 0.5462 | 279/277/283 | 4614 | 4269 | 39.98 | 0.1816 |
| 8192 | baseline | C0 | 0.6914 | 349/352/361 | 501.9 | 248.6 | 3.222 | 0.000651 |
| 8192 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 8192 | baseline | B | 0.3438 | 178/173/177 | 1777 | 720.6 | 9.861 | 0.001302 |
| 8192 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | baseline | B_oracle | 0.4368 | 228/222/221 | 720.7 | 279.1 | 5.316 | 0.001953 |
| 8192 | few-shot | C0 | 0.6803 | 354/346/345 | 1893 | 177.5 | 3.024 | 0.000651 |
| 8192 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 8192 | few-shot | B | 0.6237 | 318/318/322 | 3579 | 315.3 | 5.337 | 0.001302 |
| 8192 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | few-shot | B_oracle | 0.7539 | 389/387/382 | 1564 | 181.7 | 3.643 | 0.003906 |
| 8192 | thinking | C0 | 0.7715 | 391/391/403 | 3779 | 3557 | 32.91 | 0.03906 |
| 8192 | thinking | A | 0.1426 | 72/71/76 | 1.59e+04 | 1.474e+04 | 137.3 | 0.02604 |
| 8192 | thinking | B | 0.6003 | 307/306/309 | 7924 | 7343 | 67.32 | 0.02045 |
| 8192 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | thinking | B_oracle | 0.6615 | 336/332/348 | 4207 | 3921 | 36.9 | 0.01432 |

## Python drafts

Thinking-mode C0 traces (RQ1) and B and B_oracle (BO) traces (RQ2) per configuration: the share with a Python draft, and draft tokens as a share of reasoning tokens (§6.3). Pooled over runs.

| question | kind | config | traces | drafted | draft_rate | draft_tokens | reasoning_tokens | token_share |
|---|---|---|---|---|---|---|---|---|
| RQ1 | C0 | thinking | 1536 | 20 | 0.01302 | 815 | 4211161 | 0.0001935 |
| RQ2 | B | thinking | 1529 | 25 | 0.01635 | 1276 | 3559183 | 0.0003585 |
| RQ2 | BO | thinking | 1536 | 52 | 0.03385 | 2335 | 3862721 | 0.0006045 |

### Drafted vs not drafted, within task

Tasks with both drafted and non-drafted runs of the same kind and configuration: mean reasoning tokens and pass rate, each averaged per task first and then over tasks.

| kind | config | tasks | tokens_drafted | tokens_not_drafted | pass_drafted | pass_not_drafted |
|---|---|---|---|---|---|---|
| C0 | thinking | 17 | 4031 | 3028 | 0.7647 | 0.7941 |
| B | thinking | 21 | 5714 | 3610 | 0.5238 | 0.5476 |
| BO | thinking | 41 | 4749 | 3960 | 0.6707 | 0.6341 |

### Region categories and inline Python

A quotation only copies the prompt and is not a draft. An edited copy is mostly copied with some lines changed, and a new draft copies nothing; both are drafts. Inline counts are exploratory and never make a trace a draft: a fragment in the prompt is referenced, clear Python elsewhere is new, and a fragment valid in both languages is ambiguous.

| kind | config | traces | quotation_regions | edited_copy_regions | new_draft_regions | edited_copy_tokens | new_draft_tokens | inline_referenced | inline_new | inline_ambiguous | traces_with_inline_new |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 | thinking | 1536 | 0 | 0 | 27 | 0 | 815 | 1487 | 116 | 21639 | 50 |
| B | thinking | 1529 | 143 | 21 | 14 | 933 | 343 | 11739 | 2897 | 9139 | 262 |
| BO | thinking | 1536 | 363 | 43 | 27 | 1713 | 622 | 14855 | 2171 | 10663 | 356 |
