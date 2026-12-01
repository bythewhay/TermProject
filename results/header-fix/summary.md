# Analysis summary

**Header-fix sensitivity check, not the scoring track:** every program that failed to compile takes its outcome and times from `study header-check`, which compiled it again with `#include <bits/stdc++.h>` first.

Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3. Runs: 1, 2, 3. 512 tasks, 23040 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Tokens of a correct attempt is the mean over a run's solved attempts alone, failures left out. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens of a correct attempt (total) | tokens of a correct attempt (total), per run | tokens of a correct attempt (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 152 | 115/112/118 | 0.7566 | 0.7566; 0.7368; 0.7763 | 0.7368 to 0.7763 | 701.2 | 699.5; 722.2; 681.9 | 681.9 to 722.2 | 499.1 | 498; 498.4; 500.8 | 498 to 500.8 | 347.2 | 345.7; 358.9; 337.1 | 337.1 to 358.9 | 4.008 | 3.993; 4.131; 3.898 | 3.898 to 4.131 | 2.424 | 2.415; 2.443; 2.415 | 2.415 to 2.443 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 360 | 236/243/248 | 0.6731 | 0.6556; 0.675; 0.6889 | 0.6556 to 0.6889 | 411.7 | 399.9; 454.9; 380.4 | 380.4 to 454.9 | 246.7 | 247.3; 246.6; 246.2 | 246.2 to 247.3 | 209.7 | 192.5; 253.4; 183.1 | 183.1 to 253.4 | 2.938 | 2.77; 3.389; 2.655 | 2.655 to 3.389 | 1.375 | 1.224; 1.677; 1.225 | 1.224 to 1.677 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| baseline | C0 | combined | 512 | 351/355/366 | 0.6979 | 0.6855; 0.6934; 0.7148 | 0.6855 to 0.7148 | 505 | 498.1; 539.2; 477.6 | 477.6 to 539.2 | 327.9 | 329.4; 326.1; 328.3 | 326.1 to 329.4 | 254 | 242.7; 286.7; 232.7 | 232.7 to 286.7 | 3.283 | 3.171; 3.623; 3.056 | 3.056 to 3.623 | 1.687 | 1.577; 1.904; 1.578 | 1.577 to 1.904 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |
| baseline | A | humaneval | 152 | 17/16/18 | 0.1118 | 0.1118; 0.1053; 0.1184 | 0.1053 to 0.1184 | 3651 | 3662; 3865; 3426 | 3426 to 3865 | 355.3 | 361; 354.3; 350.7 | 350.7 to 361 | 1542 | 1558; 1629; 1438 | 1438 to 1629 | 21.6 | 21.68; 22.82; 20.31 | 20.31 to 22.82 | 2.984 | 2.999; 2.977; 2.977 | 2.977 to 2.999 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | mbpp | 360 | 74/70/76 | 0.2037 | 0.2056; 0.1944; 0.2111 | 0.1944 to 0.2111 | 1181 | 1168; 1233; 1140 | 1140 to 1233 | 221.5 | 222.2; 219.9; 222.3 | 219.9 to 222.3 | 477.3 | 472.4; 497.1; 462.4 | 462.4 to 497.1 | 8.71 | 8.599; 9.098; 8.431 | 8.431 to 9.098 | 2.33 | 2.321; 2.334; 2.335 | 2.321 to 2.335 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | combined | 512 | 91/86/94 | 0.1764 | 0.1777; 0.168; 0.1836 | 0.168 to 0.1836 | 1645 | 1634; 1723; 1578 | 1578 to 1723 | 246.6 | 248.1; 244.9; 246.9 | 244.9 to 248.1 | 677.4 | 675.1; 707.7; 649.3 | 649.3 to 707.7 | 11.13 | 11.04; 11.65; 10.71 | 10.71 to 11.65 | 2.524 | 2.522; 2.525; 2.526 | 2.522 to 2.526 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | humaneval | 152 | 106/104/100 | 0.6798 | 0.6974; 0.6842; 0.6579 | 0.6579 to 0.6974 | 1072 | 1052; 1064; 1099 | 1052 to 1099 | 720.4 | 721.9; 720.4; 718.9 | 718.9 to 721.9 | 437.5 | 433.5; 433.6; 445.5 | 433.5 to 445.5 | 5.774 | 5.657; 5.688; 5.977 | 5.657 to 5.977 | 3.625 | 3.661; 3.618; 3.594 | 3.594 to 3.661 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | mbpp | 360 | 237/237/236 | 0.6574 | 0.6583; 0.6583; 0.6556 | 0.6556 to 0.6583 | 899.1 | 809.2; 1010; 878.6 | 809.2 to 1010 | 506.6 | 504.2; 506.3; 509.3 | 504.2 to 509.3 | 390.5 | 300.9; 502.2; 368.3 | 300.9 to 502.2 | 5.574 | 4.66; 6.693; 5.368 | 4.66 to 6.693 | 3.345 | 2.736; 4.104; 3.194 | 2.736 to 4.104 | 0.001852 | 0; 0.004167; 0.001389 | 0 to 0.004167 |
| baseline | B | combined | 512 | 343/341/336 | 0.6641 | 0.6699; 0.666; 0.6562 | 0.6562 to 0.6699 | 951.6 | 884.1; 1026; 944.3 | 884.1 to 1026 | 571.6 | 571.5; 571.6; 571.7 | 571.5 to 571.7 | 404.8 | 341.9; 481.2; 391.3 | 341.9 to 481.2 | 5.635 | 4.968; 6.387; 5.549 | 4.968 to 6.387 | 3.428 | 3.01; 3.96; 3.313 | 3.01 to 3.96 | 0.001302 | 0; 0.00293; 0.0009766 | 0 to 0.00293 |
| baseline | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 152 | 126/121/122 | 0.8092 | 0.8289; 0.7961; 0.8026 | 0.7961 to 0.8289 | 392.9 | 383.9; 399.6; 395.3 | 383.9 to 399.6 | 310.7 | 313.6; 308.9; 309.5 | 308.9 to 313.6 | 153.1 | 149.8; 155.9; 153.6 | 149.8 to 155.9 | 2.824 | 2.759; 2.871; 2.842 | 2.759 to 2.871 | 2.023 | 2.019; 2.04; 2.011 | 2.011 to 2.04 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 360 | 293/292/289 | 0.8093 | 0.8139; 0.8111; 0.8028 | 0.8028 to 0.8139 | 415.5 | 468.7; 413.5; 364.2 | 364.2 to 468.7 | 283.9 | 283.7; 283.7; 284.3 | 283.7 to 284.3 | 177.8 | 232.4; 176.3; 124.6 | 124.6 to 232.4 | 3.432 | 3.98; 3.41; 2.908 | 2.908 to 3.98 | 2.282 | 2.74; 2.274; 1.833 | 1.833 to 2.74 | 0.002778 | 0.005556; 0.002778; 0 | 0 to 0.005556 |
| baseline | B_oracle | combined | 512 | 419/413/411 | 0.8092 | 0.8184; 0.8066; 0.8027 | 0.8027 to 0.8184 | 408.7 | 443.2; 409.5; 373.5 | 373.5 to 443.2 | 291.9 | 292.7; 291.1; 291.8 | 291.1 to 292.7 | 170.4 | 207.5; 170.4; 133.2 | 133.2 to 207.5 | 3.251 | 3.612; 3.252; 2.888 | 2.888 to 3.612 | 2.205 | 2.526; 2.204; 1.885 | 1.885 to 2.526 | 0.001953 | 0.003906; 0.001953; 0 | 0 to 0.003906 |
| few-shot | C0 | humaneval | 152 | 110/107/109 | 0.7149 | 0.7237; 0.7039; 0.7171 | 0.7039 to 0.7237 | 1953 | 1923; 1986; 1949 | 1923 to 1986 | 1376 | 1377; 1376; 1374 | 1374 to 1377 | 190.6 | 182.5; 196.6; 192.7 | 182.5 to 196.6 | 3.083 | 2.993; 3.154; 3.101 | 2.993 to 3.154 | 1.61 | 1.589; 1.613; 1.629 | 1.589 to 1.629 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 360 | 246/240/237 | 0.6694 | 0.6833; 0.6667; 0.6583 | 0.6583 to 0.6833 | 1867 | 1873; 1852; 1876 | 1852 to 1876 | 1218 | 1219; 1218; 1218 | 1218 to 1219 | 181.7 | 222.3; 159.9; 162.9 | 159.9 to 222.3 | 3.116 | 3.524; 2.886; 2.937 | 2.886 to 3.524 | 1.472 | 1.78; 1.314; 1.323 | 1.314 to 1.78 | 0.0009259 | 0.002778; 0; 0 | 0 to 0.002778 |
| few-shot | C0 | combined | 512 | 356/347/346 | 0.6829 | 0.6953; 0.6777; 0.6758 | 0.6758 to 0.6953 | 1894 | 1888; 1893; 1899 | 1888 to 1899 | 1267 | 1268; 1267; 1267 | 1267 to 1268 | 184.5 | 210; 171.2; 172.3 | 171.2 to 210 | 3.106 | 3.36; 2.968; 2.989 | 2.968 to 3.36 | 1.513 | 1.723; 1.403; 1.414 | 1.403 to 1.723 | 0.000651 | 0.001953; 0; 0 | 0 to 0.001953 |
| few-shot | A | humaneval | 152 | 24/23/25 | 0.1579 | 0.1579; 0.1513; 0.1645 | 0.1513 to 0.1645 | 7230 | 7223; 7535; 6932 | 6932 to 7535 | 1086 | 1086; 1087; 1085 | 1085 to 1087 | 493.9 | 495; 513.7; 473.1 | 473.1 to 513.7 | 11.65 | 11.66; 12.1; 11.2 | 11.2 to 12.1 | 2.402 | 2.407; 2.4; 2.4 | 2.4 to 2.407 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 360 | 70/72/73 | 0.1991 | 0.1944; 0.2; 0.2028 | 0.1944 to 0.2028 | 5218 | 5341; 5196; 5118 | 5118 to 5341 | 1024 | 1024; 1024; 1024 | 1024 to 1024 | 343.9 | 352.3; 345.2; 334.1 | 334.1 to 352.3 | 8.969 | 9.446; 8.809; 8.654 | 8.654 to 9.446 | 2.329 | 2.379; 2.307; 2.299 | 2.299 to 2.379 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | combined | 512 | 94/95/98 | 0.1868 | 0.1836; 0.1855; 0.1914 | 0.1836 to 0.1914 | 5722 | 5822; 5762; 5581 | 5581 to 5822 | 1040 | 1040; 1039; 1040 | 1039 to 1040 | 381.4 | 388.7; 386; 369.6 | 369.6 to 388.7 | 9.64 | 10.01; 9.605; 9.302 | 9.302 to 10.01 | 2.35 | 2.387; 2.335; 2.329 | 2.329 to 2.387 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 152 | 105/104/106 | 0.6908 | 0.6908; 0.6842; 0.6974 | 0.6842 to 0.6974 | 3338 | 3338; 3374; 3304 | 3304 to 3374 | 2289 | 2294; 2283; 2291 | 2283 to 2294 | 290.3 | 289.4; 296.5; 285.1 | 285.1 to 296.5 | 4.821 | 4.817; 4.888; 4.758 | 4.758 to 4.888 | 3.292 | 3.285; 3.31; 3.28 | 3.28 to 3.31 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 360 | 236/237/236 | 0.6565 | 0.6556; 0.6583; 0.6556 | 0.6556 to 0.6583 | 3399 | 3382; 3370; 3446 | 3370 to 3446 | 2147 | 2149; 2146; 2145 | 2145 to 2149 | 343.4 | 321.7; 321.8; 386.6 | 321.7 to 386.6 | 5.603 | 5.467; 5.328; 6.014 | 5.328 to 6.014 | 3.609 | 3.51; 3.442; 3.876 | 3.442 to 3.876 | 0.001852 | 0.001389; 0.001389; 0.002778 | 0.001389 to 0.002778 |
| few-shot | B | combined | 512 | 341/341/342 | 0.6667 | 0.666; 0.666; 0.668 | 0.666 to 0.668 | 3381 | 3368; 3371; 3402 | 3368 to 3402 | 2190 | 2193; 2188; 2190 | 2188 to 2193 | 327 | 311.8; 314.1; 355.2 | 311.8 to 355.2 | 5.362 | 5.267; 5.194; 5.625 | 5.194 to 5.625 | 3.515 | 3.443; 3.403; 3.699 | 3.403 to 3.699 | 0.001302 | 0.0009766; 0.0009766; 0.001953 | 0.0009766 to 0.001953 |
| few-shot | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 152 | 118/117/115 | 0.7675 | 0.7763; 0.7697; 0.7566 | 0.7566 to 0.7763 | 1521 | 1504; 1519; 1542 | 1504 to 1542 | 1153 | 1154; 1155; 1150 | 1150 to 1155 | 162.4 | 160; 163.7; 163.5 | 160 to 163.7 | 3.166 | 3.111; 3.157; 3.231 | 3.111 to 3.231 | 2.254 | 2.241; 2.273; 2.247 | 2.241 to 2.273 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 360 | 303/301/308 | 0.8444 | 0.8417; 0.8361; 0.8556 | 0.8361 to 0.8556 | 1455 | 1461; 1415; 1489 | 1415 to 1489 | 1130 | 1130; 1131; 1129 | 1129 to 1131 | 221.8 | 223.5; 169.6; 272.1 | 169.6 to 272.1 | 4.031 | 4.049; 3.513; 4.53 | 3.513 to 4.53 | 2.954 | 2.958; 2.486; 3.417 | 2.486 to 3.417 | 0.005556 | 0.005556; 0.002778; 0.008333 | 0.002778 to 0.008333 |
| few-shot | B_oracle | combined | 512 | 421/418/423 | 0.8216 | 0.8223; 0.8164; 0.8262 | 0.8164 to 0.8262 | 1474 | 1473; 1444; 1504 | 1444 to 1504 | 1136 | 1137; 1138; 1135 | 1135 to 1138 | 205.4 | 205.7; 167.9; 242.6 | 167.9 to 242.6 | 3.792 | 3.786; 3.414; 4.177 | 3.414 to 4.177 | 2.746 | 2.745; 2.423; 3.07 | 2.423 to 3.07 | 0.003906 | 0.003906; 0.001953; 0.005859 | 0.001953 to 0.005859 |
| thinking | C0 | humaneval | 152 | 134/135/138 | 0.8925 | 0.8816; 0.8882; 0.9079 | 0.8816 to 0.9079 | 4182 | 4225; 4370; 3952 | 3952 to 4370 | 3311 | 3284; 3473; 3176 | 3176 to 3473 | 3887 | 3926; 4073; 3661 | 3661 to 4073 | 36.35 | 36.77; 38.1; 34.19 | 34.19 to 38.1 | 31.78 | 31.78; 33.23; 30.33 | 30.33 to 33.23 | 0.01316 | 0.01316; 0.01974; 0.006579 | 0.006579 to 0.01974 |
| thinking | C0 | mbpp | 360 | 272/275/279 | 0.7648 | 0.7556; 0.7639; 0.775 | 0.7556 to 0.775 | 3620 | 3674; 3677; 3509 | 3509 to 3677 | 2376 | 2349; 2387; 2392 | 2349 to 2392 | 3447 | 3500; 3504; 3339 | 3339 to 3504 | 31.95 | 32.47; 32.48; 30.91 | 30.91 to 32.48 | 23.82 | 23.92; 24.21; 23.34 | 23.34 to 24.21 | 0.006481 | 0.008333; 0.008333; 0.002778 | 0.002778 to 0.008333 |
| thinking | C0 | combined | 512 | 406/410/417 | 0.8027 | 0.793; 0.8008; 0.8145 | 0.793 to 0.8145 | 3806 | 3856; 3905; 3655 | 3655 to 3905 | 2684 | 2658; 2744; 2651 | 2651 to 2744 | 3592 | 3640; 3692; 3445 | 3445 to 3692 | 33.4 | 33.89; 34.33; 31.99 | 31.99 to 34.33 | 26.18 | 26.25; 26.88; 25.41 | 25.41 to 26.88 | 0.008464 | 0.009766; 0.01172; 0.003906 | 0.003906 to 0.01172 |
| thinking | A | humaneval | 152 | 25/22/23 | 0.1535 | 0.1645; 0.1447; 0.1513 | 0.1447 to 0.1645 | 1.838e+04 | 1.64e+04; 1.911e+04; 1.963e+04 | 1.64e+04 to 1.963e+04 | 2282 | 2432; 1799; 2614 | 1799 to 2614 | 1.687e+04 | 1.499e+04; 1.751e+04; 1.81e+04 | 1.499e+04 to 1.81e+04 | 158.2 | 140.4; 163.9; 170.3 | 140.4 to 170.3 | 24.77 | 23.66; 24.31; 26.36 | 23.66 to 26.36 | 0.01096 | 0.006579; 0.006579; 0.01974 | 0.006579 to 0.01974 |
| thinking | A | mbpp | 360 | 77/79/81 | 0.2194 | 0.2139; 0.2194; 0.225 | 0.2139 to 0.225 | 9874 | 1.057e+04; 9688; 9360 | 9360 to 1.057e+04 | 1768 | 1924; 1652; 1728 | 1652 to 1924 | 9239 | 9922; 9054; 8742 | 8742 to 9922 | 86.76 | 93.68; 84.71; 81.9 | 81.9 to 93.68 | 19.58 | 20.6; 19.15; 18.99 | 18.99 to 20.6 | 0.001852 | 0.002778; 0.002778; 0 | 0 to 0.002778 |
| thinking | A | combined | 512 | 102/101/104 | 0.1999 | 0.1992; 0.1973; 0.2031 | 0.1973 to 0.2031 | 1.179e+04 | 1.2e+04; 1.174e+04; 1.163e+04 | 1.163e+04 to 1.2e+04 | 1885 | 2048; 1684; 1924 | 1684 to 2048 | 1.096e+04 | 1.117e+04; 1.09e+04; 1.081e+04 | 1.081e+04 to 1.117e+04 | 102.9 | 105.1; 102; 101.5 | 101.5 to 105.1 | 21.12 | 21.51; 20.68; 21.17 | 20.68 to 21.51 | 0.004557 | 0.003906; 0.003906; 0.005859 | 0.003906 to 0.005859 |
| thinking | B | humaneval | 152 | 131/134/133 | 0.8728 | 0.8618; 0.8816; 0.875 | 0.8618 to 0.8816 | 6413 | 6098; 6418; 6723 | 6098 to 6723 | 4967 | 4650; 5081; 5171 | 4650 to 5171 | 5929 | 5608; 5937; 6241 | 5608 to 6241 | 54.68 | 51.45; 54.69; 57.89 | 51.45 to 57.89 | 47.67 | 44.28; 48.13; 50.61 | 44.28 to 50.61 | 0.007737 | 0.0033; 0.0033; 0.01661 | 0.0033 to 0.01661 |
| thinking | B | mbpp | 360 | 274/277/276 | 0.7657 | 0.7611; 0.7694; 0.7667 | 0.7611 to 0.7694 | 6158 | 6322; 6084; 6067 | 6067 to 6322 | 4295 | 4391; 4298; 4195 | 4195 to 4391 | 5733 | 5895; 5661; 5643 | 5643 to 5895 | 52.77 | 54.47; 52; 51.85 | 51.85 to 54.47 | 40.26 | 41.3; 39.86; 39.61 | 39.61 to 41.3 | 0.001391 | 0.002782; 0.001391; 0 | 0 to 0.002782 |
| thinking | B | combined | 512 | 405/411/409 | 0.7975 | 0.791; 0.8027; 0.7988 | 0.791 to 0.8027 | 6241 | 6249; 6193; 6280 | 6193 to 6280 | 4513 | 4475; 4553; 4513 | 4475 to 4553 | 5797 | 5802; 5751; 5837 | 5751 to 5837 | 53.4 | 53.49; 52.88; 53.81 | 52.88 to 53.81 | 42.46 | 42.19; 42.31; 42.88 | 42.19 to 42.88 | 0.003263 | 0.002935; 0.001957; 0.004897 | 0.001957 to 0.004897 |
| thinking | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 152 | 139/137/138 | 0.9079 | 0.9145; 0.9013; 0.9079 | 0.9013 to 0.9145 | 3338 | 3293; 3363; 3359 | 3293 to 3363 | 2887 | 2882; 2872; 2908 | 2872 to 2908 | 3129 | 3085; 3152; 3150 | 3085 to 3152 | 29.26 | 28.8; 29.45; 29.52 | 28.8 to 29.52 | 26.3 | 26.11; 26.28; 26.5 | 26.11 to 26.5 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 360 | 320/323/331 | 0.9019 | 0.8889; 0.8972; 0.9194 | 0.8889 to 0.9194 | 3022 | 2933; 3053; 3078 | 2933 to 3078 | 2544 | 2434; 2502; 2696 | 2434 to 2696 | 2813 | 2721; 2843; 2873 | 2721 to 2873 | 26.71 | 25.83; 27.05; 27.25 | 25.83 to 27.25 | 23.62 | 22.5; 23.8; 24.57 | 22.5 to 24.57 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| thinking | B_oracle | combined | 512 | 459/460/469 | 0.9036 | 0.8965; 0.8984; 0.916 | 0.8965 to 0.916 | 3116 | 3042; 3146; 3161 | 3042 to 3161 | 2647 | 2570; 2612; 2758 | 2570 to 2758 | 2907 | 2832; 2935; 2955 | 2832 to 2955 | 27.47 | 26.73; 27.76; 27.92 | 26.73 to 27.92 | 24.41 | 23.57; 24.53; 25.14 | 23.57 to 25.14 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |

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
| baseline | C0 | 73.1 | 2329 | 0 | 0 | 1115 | 72.17 | 0.04759 | 1.516 | 0 | 0 | 0.7262 | 0.04699 |
| baseline | A | 71.81 | 1543 | 596.8 | 178.7 | 622.3 | 24.8 | 0.04675 | 1.005 | 0.3886 | 0.1164 | 0.4052 | 0.01615 |
| baseline | B | 147.8 | 3590 | 596.8 | 0 | 1412 | 67.77 | 0.09624 | 2.337 | 0.3886 | 0 | 0.9193 | 0.04412 |
| baseline | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| baseline | B_oracle | 76.57 | 1873 | 601.9 | 0 | 1492 | 48.69 | 0.04985 | 1.219 | 0.3918 | 0 | 0.9717 | 0.0317 |
| few-shot | C0 | 411.9 | 1706 | 0 | 0 | 1142 | 84.32 | 0.2682 | 1.111 | 0 | 0 | 0.7434 | 0.0549 |
| few-shot | A | 351.5 | 940.1 | 630.3 | 178.7 | 664.6 | 78.59 | 0.2288 | 0.6121 | 0.4103 | 0.1164 | 0.4327 | 0.05116 |
| few-shot | B | 715.2 | 2998 | 630.3 | 0 | 1148 | 72.91 | 0.4656 | 1.952 | 0.4103 | 0 | 0.7472 | 0.04747 |
| few-shot | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| few-shot | B_oracle | 365.4 | 2408 | 601.9 | 0 | 1412 | 40.39 | 0.2379 | 1.568 | 0.3918 | 0 | 0.9192 | 0.02629 |
| thinking | C0 | 71.51 | 3.994e+04 | 0 | 0 | 1160 | 51.87 | 0.04655 | 26 | 0 | 0 | 0.7553 | 0.03377 |
| thinking | A | 70.57 | 3.008e+04 | 623.3 | 177.9 | 626.3 | 71.84 | 0.04594 | 19.58 | 0.4058 | 0.1158 | 0.4077 | 0.04677 |
| thinking | B | 145.7 | 6.331e+04 | 623.3 | 0 | 1325 | 54.15 | 0.09488 | 41.22 | 0.4058 | 0 | 0.8628 | 0.03525 |
| thinking | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| thinking | B_oracle | 75.31 | 3.597e+04 | 601.9 | 0 | 1483 | 40.93 | 0.04903 | 23.42 | 0.3918 | 0 | 0.9657 | 0.02665 |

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
| mbpp_410_min_val | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_462_combinations_list | mbpp | 45 | compile_error, transpiler_rejection, truncation | stub does not compile |
| mbpp_563_extract_values | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_568_empty_list | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_579_find_dissimilar | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
| mbpp_585_expensive_items | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_65_recursive_list_sum | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_67_bell_number | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection, truncation | no |
| mbpp_724_power_base_sum | mbpp | 45 | failed_test, sanitizer_error, transpiler_rejection | no |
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
| B | baseline | 747 | 0 | 0 | 747 |
| B | few-shot | 199 | 0 | 0 | 199 |
| B | thinking | 374 | 0 | 0 | 374 |
| B_oracle | baseline | 699 | 0 | 0 | 699 |
| B_oracle | few-shot | 170 | 0 | 0 | 170 |
| B_oracle | thinking | 387 | 0 | 0 | 387 |
| C0 | baseline | 92 | 0 | 0 | 92 |
| C0 | few-shot | 85 | 0 | 0 | 85 |
| C0 | thinking | 83 | 0 | 0 | 83 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | True | 271 | 66850 |
| baseline | A | True | False | 923 | 277588 |
| baseline | A | False | False | 342 | 100751 |
| baseline | B | True | True | 1004 | 573144 |
| baseline | B | True | False | 190 | 135310 |
| baseline | B | False | True | 16 | 9896 |
| baseline | B | False | False | 326 | 252141 |
| few-shot | A | True | True | 287 | 298350 |
| few-shot | A | True | False | 855 | 915283 |
| few-shot | A | False | False | 394 | 427926 |
| few-shot | B | True | True | 1005 | 2199921 |
| few-shot | B | True | False | 137 | 339337 |
| few-shot | B | False | True | 19 | 43106 |
| few-shot | B | False | False | 375 | 879320 |
| thinking | A | True | True | 307 | 579092 |
| thinking | A | True | False | 1011 | 2206373 |
| thinking | A | False | False | 218 | 834000 |
| thinking | B | True | True | 1220 | 5493185 |
| thinking | B | True | False | 98 | 701385 |
| thinking | B | False | True | 5 | 36051 |
| thinking | B | False | False | 213 | 1414233 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 342 | 0.04678 |
| few-shot | 394 | 0.04822 |
| thinking | 211 | 0.0237 |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 0.7566 | 0.8289 | -0.07237 | -0.1338 | -0.01535 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 701.2 | 491.4 | 209.8 | 149.1 | 285.8 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 347.2 | 207.5 | 139.7 | 103.2 | 185 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 3.046 | 1.829 | 1.217 | 0.8971 | 1.613 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 530.2 | 407.4 | 122.9 | 97.11 | 149.5 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 262.6 | 172 | 90.56 | 70.45 | 110.5 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 2.303 | 1.516 | 0.7871 | 0.6131 | 0.9632 | 152 | 115/112/118 | 127/126/125 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6731 | 0.7556 | -0.08241 | -0.1259 | -0.04074 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 411.7 | 317.9 | 93.81 | 51.85 | 156.9 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 209.7 | 128.6 | 81.11 | 48.85 | 137.4 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.86 | 1.132 | 0.7275 | 0.414 | 1.287 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 277.1 | 240.2 | 36.88 | 17.58 | 69.51 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 141.1 | 97.13 | 43.99 | 25.77 | 76.08 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.252 | 0.8554 | 0.3964 | 0.2163 | 0.7186 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.6979 | 0.7773 | -0.07943 | -0.1133 | -0.04491 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 505 | 372.9 | 132.1 | 95.55 | 180.5 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 254 | 153.5 | 100.5 | 73.68 | 140.9 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.243 | 1.353 | 0.8898 | 0.6343 | 1.287 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 352.2 | 289.8 | 62.41 | 44.87 | 88.86 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 177.2 | 119.4 | 57.82 | 41.76 | 82.23 | 512 | 351/355/366 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.564 | 1.052 | 0.5124 | 0.3578 | 0.7565 | 512 | 351/355/366 | 400/396/398 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 0.7149 | 0.7632 | -0.04825 | -0.1141 | 0.01535 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 1953 | 1494 | 458.6 | 310.1 | 639.6 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 190.6 | 102.1 | 88.52 | 67.29 | 115.2 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 2.063 | 1.198 | 0.8655 | 0.6553 | 1.126 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 1396 | 1140 | 255.6 | 240.2 | 274.1 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 136.2 | 77.9 | 58.32 | 48.1 | 70.73 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 1.475 | 0.9139 | 0.5606 | 0.4697 | 0.6721 | 152 | 110/107/109 | 115/116/117 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | 0.6694 | 0.7352 | -0.06574 | -0.1065 | -0.02313 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | 1867 | 1413 | 454.4 | 339.1 | 581 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | 181.7 | 93.08 | 88.63 | 57.31 | 141.9 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | 1.996 | 1.102 | 0.8938 | 0.569 | 1.442 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | 1250 | 1039 | 211.4 | 192 | 244.6 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | 121.9 | 68.43 | 53.5 | 34.97 | 86.11 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | 1.339 | 0.8101 | 0.5288 | 0.3426 | 0.8623 | 360 | 246/240/237 | 265/263/266 | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 0.6829 | 0.7435 | -0.06055 | -0.09701 | -0.02604 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 1894 | 1437 | 456.2 | 364.1 | 559.2 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 184.5 | 95.82 | 88.69 | 64.69 | 127.1 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 2.017 | 1.131 | 0.886 | 0.6423 | 1.272 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 1293 | 1069 | 224.5 | 208.6 | 249.7 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 126.2 | 71.24 | 54.93 | 40.95 | 79.13 | 512 | 356/347/346 | 380/379/383 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 1.379 | 0.8409 | 0.5383 | 0.3983 | 0.7832 | 512 | 356/347/346 | 380/379/383 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.8925 | 0.9452 | -0.05263 | -0.08991 | -0.01754 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 4182 | 2974 | 1208 | 850.2 | 1598 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 3887 | 2730 | 1157 | 809.3 | 1534 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 35.48 | 24.66 | 10.82 | 7.4 | 14.45 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 3731 | 2811 | 920.3 | 665.2 | 1191 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3468 | 2580 | 888 | 634.9 | 1156 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 31.65 | 23.3 | 8.346 | 5.803 | 11.03 | 152 | 134/135/138 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7648 | 0.8213 | -0.05648 | -0.08241 | -0.03241 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3620 | 2636 | 984.5 | 727.3 | 1253 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3447 | 2466 | 981.3 | 729 | 1240 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 30.98 | 22.01 | 8.97 | 6.622 | 11.44 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2768 | 2164 | 603.7 | 464.1 | 740.6 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2636 | 2025 | 610.8 | 472.2 | 746.6 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 23.69 | 18.07 | 5.613 | 4.259 | 6.952 | 360 | 272/275/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.8027 | 0.8581 | -0.05534 | -0.07682 | -0.03581 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 3806 | 2746 | 1059 | 851 | 1296 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3592 | 2552 | 1040 | 836.7 | 1270 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 32.46 | 22.88 | 9.587 | 7.669 | 11.84 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 3054 | 2356 | 697.7 | 569.6 | 827.9 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2883 | 2190 | 693.1 | 565.9 | 822.2 | 512 | 406/410/417 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 26.05 | 19.63 | 6.425 | 5.179 | 7.701 | 512 | 406/410/417 | 438/443/437 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; B against A; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0.1118 | 0.7566 | -0.6447 | -0.7171 | -0.5657 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | 3651 | 701.2 | 2950 | 1807 | 5379 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | 1542 | 347.2 | 1194 | 701.9 | 2216 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | 21.6 | 4.008 | 17.59 | 10.9 | 31.69 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.2037 | 0.6731 | -0.4694 | -0.5204 | -0.4167 | 360 | 74/70/76 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1181 | 411.7 | 768.8 | 567.3 | 1044 | 360 | 74/70/76 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 477.3 | 209.7 | 267.6 | 173.1 | 383.9 | 360 | 74/70/76 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 8.71 | 2.938 | 5.771 | 4.299 | 7.771 | 360 | 74/70/76 | 236/243/248 | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.1764 | 0.6979 | -0.5215 | -0.5677 | -0.4785 | 512 | 91/86/94 | 351/355/366 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 1645 | 505 | 1140 | 877.5 | 1514 | 512 | 91/86/94 | 351/355/366 | 0 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 677.4 | 254 | 423.3 | 309 | 582.5 | 512 | 91/86/94 | 351/355/366 | 0 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 11.13 | 3.283 | 7.849 | 6.138 | 10.32 | 512 | 91/86/94 | 351/355/366 | 0 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.6798 | 0.7566 | -0.07675 | -0.1425 | -0.008772 | 152 | 106/104/100 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 1072 | 701.2 | 370.5 | 277.4 | 479.7 | 152 | 106/104/100 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 437.5 | 347.2 | 90.32 | 45.45 | 140 | 152 | 106/104/100 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 5.774 | 4.008 | 1.766 | 1.188 | 2.42 | 152 | 106/104/100 | 115/112/118 | 0 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.6574 | 0.6731 | -0.01574 | -0.05648 | 0.02685 | 360 | 237/237/236 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 899.1 | 411.7 | 487.4 | 376.2 | 616.5 | 360 | 237/237/236 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 390.5 | 209.7 | 180.8 | 83.56 | 294.8 | 360 | 237/237/236 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 5.574 | 2.938 | 2.636 | 1.623 | 3.834 | 360 | 237/237/236 | 236/243/248 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.6641 | 0.6979 | -0.03385 | -0.06771 | -0.000651 | 512 | 343/341/336 | 351/355/366 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 951.6 | 505 | 446.6 | 364.1 | 539.6 | 512 | 343/341/336 | 351/355/366 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 404.8 | 254 | 150.8 | 84.07 | 229 | 512 | 343/341/336 | 351/355/366 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 5.635 | 3.283 | 2.351 | 1.639 | 3.146 | 512 | 343/341/336 | 351/355/366 | 0 |
| baseline: B vs A | humaneval | pass@1 | baseline/B | baseline/A | 0.6798 | 0.1118 | 0.568 | 0.489 | 0.6404 | 152 | 106/104/100 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | tokens per correct | baseline/B | baseline/A | 1072 | 3651 | -2579 | -4984 | -1443 | 152 | 106/104/100 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | generated tokens per correct | baseline/B | baseline/A | 437.5 | 1542 | -1104 | -2101 | -622.9 | 152 | 106/104/100 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | seconds per correct | baseline/B | baseline/A | 5.774 | 21.6 | -15.83 | -29.82 | -9.222 | 152 | 106/104/100 | 17/16/18 | 0 |
| baseline: B vs A | mbpp | pass@1 | baseline/B | baseline/A | 0.6574 | 0.2037 | 0.4537 | 0.4037 | 0.5028 | 360 | 237/237/236 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | tokens per correct | baseline/B | baseline/A | 899.1 | 1181 | -281.4 | -544.2 | -68.52 | 360 | 237/237/236 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | generated tokens per correct | baseline/B | baseline/A | 390.5 | 477.3 | -86.85 | -215.9 | 42.14 | 360 | 237/237/236 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | seconds per correct | baseline/B | baseline/A | 5.574 | 8.71 | -3.136 | -5.109 | -1.425 | 360 | 237/237/236 | 74/70/76 | 0 |
| baseline: B vs A | combined | pass@1 | baseline/B | baseline/A | 0.6641 | 0.1764 | 0.4876 | 0.4466 | 0.528 | 512 | 343/341/336 | 91/86/94 | 0 |
| baseline: B vs A | combined | tokens per correct | baseline/B | baseline/A | 951.6 | 1645 | -693.4 | -1064 | -437.8 | 512 | 343/341/336 | 91/86/94 | 0 |
| baseline: B vs A | combined | generated tokens per correct | baseline/B | baseline/A | 404.8 | 677.4 | -272.5 | -435.6 | -150.8 | 512 | 343/341/336 | 91/86/94 | 0 |
| baseline: B vs A | combined | seconds per correct | baseline/B | baseline/A | 5.635 | 11.13 | -5.498 | -7.969 | -3.715 | 512 | 343/341/336 | 91/86/94 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1842 | 0.8092 | -0.625 | -0.6996 | -0.5461 | 152 | 28/28/28 | 126/121/122 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 392.9 | -392.9 | -433.5 | -358.3 | 152 | 28/28/28 | 126/121/122 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 153.1 | -153.1 | -174.4 | -135.1 | 152 | 28/28/28 | 126/121/122 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | 4.885 | 2.824 | 2.061 | 0.9377 | 3.994 | 152 | 28/28/28 | 126/121/122 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2722 | 0.8093 | -0.537 | -0.5898 | -0.4852 | 360 | 98/98/98 | 293/292/289 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 415.5 | -415.5 | -523 | -349.1 | 360 | 98/98/98 | 293/292/289 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 177.8 | -177.8 | -279.1 | -117.2 | 360 | 98/98/98 | 293/292/289 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.361 | 3.432 | -0.07138 | -1.21 | 0.7679 | 360 | 98/98/98 | 293/292/289 | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2461 | 0.8092 | -0.5632 | -0.6048 | -0.5195 | 512 | 126/126/126 | 419/413/411 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 408.7 | -408.7 | -481 | -358.4 | 512 | 126/126/126 | 419/413/411 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 170.4 | -170.4 | -239.3 | -126.2 | 512 | 126/126/126 | 419/413/411 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.7 | 3.251 | 0.4488 | -0.3508 | 1.173 | 512 | 126/126/126 | 419/413/411 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.1579 | 0.7149 | -0.557 | -0.6316 | -0.4759 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 7230 | 1953 | 5277 | 3251 | 8981 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 493.9 | 190.6 | 303.3 | 163.9 | 558.7 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 11.65 | 3.083 | 8.569 | 5.414 | 14.42 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.1991 | 0.6694 | -0.4704 | -0.5204 | -0.4204 | 360 | 70/72/73 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 5218 | 1867 | 3351 | 2507 | 4557 | 360 | 70/72/73 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 343.9 | 181.7 | 162.1 | 86.3 | 247.3 | 360 | 70/72/73 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 8.969 | 3.116 | 5.854 | 4.324 | 7.861 | 360 | 70/72/73 | 246/240/237 | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1868 | 0.6829 | -0.4961 | -0.5397 | -0.4538 | 512 | 94/95/98 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 5722 | 1894 | 3828 | 2974 | 4975 | 512 | 94/95/98 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 381.4 | 184.5 | 196.9 | 130.2 | 278.1 | 512 | 94/95/98 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 9.64 | 3.106 | 6.534 | 5.073 | 8.44 | 512 | 94/95/98 | 356/347/346 | 0 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.6908 | 0.7149 | -0.02412 | -0.08772 | 0.03734 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 3338 | 1953 | 1386 | 1138 | 1678 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 290.3 | 190.6 | 99.75 | 75.19 | 126.3 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 4.821 | 3.083 | 1.738 | 1.362 | 2.166 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.6565 | 0.6694 | -0.01296 | -0.05093 | 0.02593 | 360 | 236/237/236 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 3399 | 1867 | 1532 | 1314 | 1787 | 360 | 236/237/236 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 343.4 | 181.7 | 161.7 | 47.37 | 322.6 | 360 | 236/237/236 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 5.603 | 3.116 | 2.488 | 1.298 | 4.186 | 360 | 236/237/236 | 246/240/237 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.6667 | 0.6829 | -0.01628 | -0.04819 | 0.01629 | 512 | 341/341/342 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 3381 | 1894 | 1487 | 1308 | 1675 | 512 | 341/341/342 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 327 | 184.5 | 142.5 | 63.54 | 252 | 512 | 341/341/342 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 5.362 | 3.106 | 2.256 | 1.411 | 3.438 | 512 | 341/341/342 | 356/347/346 | 0 |
| few-shot: B vs A | humaneval | pass@1 | few-shot/B | few-shot/A | 0.6908 | 0.1579 | 0.5329 | 0.4496 | 0.6118 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | tokens per correct | few-shot/B | few-shot/A | 3338 | 7230 | -3892 | -7526 | -1919 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | generated tokens per correct | few-shot/B | few-shot/A | 290.3 | 493.9 | -203.6 | -448.2 | -68.31 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | seconds per correct | few-shot/B | few-shot/A | 4.821 | 11.65 | -6.83 | -12.61 | -3.781 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | mbpp | pass@1 | few-shot/B | few-shot/A | 0.6565 | 0.1991 | 0.4574 | 0.4074 | 0.5074 | 360 | 236/237/236 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | tokens per correct | few-shot/B | few-shot/A | 3399 | 5218 | -1819 | -2972 | -981.5 | 360 | 236/237/236 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | generated tokens per correct | few-shot/B | few-shot/A | 343.4 | 343.9 | -0.4807 | -129 | 162.3 | 360 | 236/237/236 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | seconds per correct | few-shot/B | few-shot/A | 5.603 | 8.969 | -3.366 | -5.668 | -1.393 | 360 | 236/237/236 | 70/72/73 | 0 |
| few-shot: B vs A | combined | pass@1 | few-shot/B | few-shot/A | 0.6667 | 0.1868 | 0.4798 | 0.4401 | 0.5228 | 512 | 341/341/342 | 94/95/98 | 0 |
| few-shot: B vs A | combined | tokens per correct | few-shot/B | few-shot/A | 3381 | 5722 | -2341 | -3468 | -1512 | 512 | 341/341/342 | 94/95/98 | 0 |
| few-shot: B vs A | combined | generated tokens per correct | few-shot/B | few-shot/A | 327 | 381.4 | -54.41 | -156.6 | 56.4 | 512 | 341/341/342 | 94/95/98 | 0 |
| few-shot: B vs A | combined | seconds per correct | few-shot/B | few-shot/A | 5.362 | 9.64 | -4.278 | -6.207 | -2.688 | 512 | 341/341/342 | 94/95/98 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1842 | 0.7675 | -0.5833 | -0.6601 | -0.5066 | 152 | 28/28/28 | 118/117/115 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1521 | -1521 | -1676 | -1405 | 152 | 28/28/28 | 118/117/115 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 162.4 | -162.4 | -185.6 | -143 | 152 | 28/28/28 | 118/117/115 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 4.885 | 3.166 | 1.718 | 0.565 | 3.677 | 152 | 28/28/28 | 118/117/115 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2722 | 0.8444 | -0.5722 | -0.625 | -0.5213 | 360 | 98/98/98 | 303/301/308 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1455 | -1455 | -1631 | -1332 | 360 | 98/98/98 | 303/301/308 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 221.8 | -221.8 | -367.4 | -115.1 | 360 | 98/98/98 | 303/301/308 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.361 | 4.031 | -0.6696 | -2.239 | 0.5256 | 360 | 98/98/98 | 303/301/308 | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2461 | 0.8216 | -0.5755 | -0.6179 | -0.5299 | 512 | 126/126/126 | 421/418/423 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1474 | -1474 | -1598 | -1374 | 512 | 126/126/126 | 421/418/423 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 205.4 | -205.4 | -312.5 | -127.5 | 512 | 126/126/126 | 421/418/423 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.7 | 3.792 | -0.09246 | -1.313 | 0.8792 | 512 | 126/126/126 | 421/418/423 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.1535 | 0.8925 | -0.739 | -0.7961 | -0.6732 | 152 | 25/22/23 | 134/135/138 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 1.838e+04 | 4182 | 1.42e+04 | 9065 | 2.366e+04 | 152 | 25/22/23 | 134/135/138 | 0 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 1.687e+04 | 3887 | 1.298e+04 | 8246 | 2.16e+04 | 152 | 25/22/23 | 134/135/138 | 0 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 158.2 | 36.35 | 121.9 | 77.09 | 203.6 | 152 | 25/22/23 | 134/135/138 | 0 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.2194 | 0.7648 | -0.5454 | -0.5935 | -0.4972 | 360 | 77/79/81 | 272/275/279 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 9874 | 3620 | 6253 | 4619 | 8501 | 360 | 77/79/81 | 272/275/279 | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 9239 | 3447 | 5792 | 4246 | 7888 | 360 | 77/79/81 | 272/275/279 | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 86.76 | 31.95 | 54.81 | 40.37 | 74.72 | 360 | 77/79/81 | 272/275/279 | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1999 | 0.8027 | -0.6029 | -0.6439 | -0.5658 | 512 | 102/101/104 | 406/410/417 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.179e+04 | 3806 | 7985 | 6235 | 1.037e+04 | 512 | 102/101/104 | 406/410/417 | 0 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.096e+04 | 3592 | 7365 | 5719 | 9589 | 512 | 102/101/104 | 406/410/417 | 0 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 102.9 | 33.4 | 69.45 | 54.21 | 90.4 | 512 | 102/101/104 | 406/410/417 | 0 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.8728 | 0.8925 | -0.01974 | -0.05263 | 0.01096 | 152 | 131/134/133 | 134/135/138 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 6413 | 4182 | 2230 | 1811 | 2750 | 152 | 131/134/133 | 134/135/138 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 5929 | 3887 | 2042 | 1633 | 2550 | 152 | 131/134/133 | 134/135/138 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 54.68 | 36.35 | 18.33 | 14.34 | 23.22 | 152 | 131/134/133 | 134/135/138 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.7657 | 0.7648 | 0.0009259 | -0.01852 | 0.02037 | 360 | 274/277/276 | 272/275/279 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 6158 | 3620 | 2537 | 2241 | 2854 | 360 | 274/277/276 | 272/275/279 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 5733 | 3447 | 2285 | 1998 | 2588 | 360 | 274/277/276 | 272/275/279 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 52.77 | 31.95 | 20.82 | 18.13 | 23.64 | 360 | 274/277/276 | 272/275/279 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.7975 | 0.8027 | -0.005208 | -0.02214 | 0.01107 | 512 | 405/411/409 | 406/410/417 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 6241 | 3806 | 2435 | 2178 | 2704 | 512 | 405/411/409 | 406/410/417 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 5797 | 3592 | 2204 | 1956 | 2462 | 512 | 405/411/409 | 406/410/417 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 53.4 | 33.4 | 19.99 | 17.6 | 22.49 | 512 | 405/411/409 | 406/410/417 | 0 |
| thinking: B vs A | humaneval | pass@1 | thinking/B | thinking/A | 0.8728 | 0.1535 | 0.7193 | 0.6535 | 0.7785 | 152 | 131/134/133 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | tokens per correct | thinking/B | thinking/A | 6413 | 1.838e+04 | -1.197e+04 | -2.141e+04 | -7001 | 152 | 131/134/133 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | generated tokens per correct | thinking/B | thinking/A | 5929 | 1.687e+04 | -1.094e+04 | -1.963e+04 | -6364 | 152 | 131/134/133 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | seconds per correct | thinking/B | thinking/A | 54.68 | 158.2 | -103.6 | -185.8 | -60.8 | 152 | 131/134/133 | 25/22/23 | 0 |
| thinking: B vs A | mbpp | pass@1 | thinking/B | thinking/A | 0.7657 | 0.2194 | 0.5463 | 0.4991 | 0.5917 | 360 | 274/277/276 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | tokens per correct | thinking/B | thinking/A | 6158 | 9874 | -3716 | -5876 | -2164 | 360 | 274/277/276 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | generated tokens per correct | thinking/B | thinking/A | 5733 | 9239 | -3507 | -5559 | -2049 | 360 | 274/277/276 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | seconds per correct | thinking/B | thinking/A | 52.77 | 86.76 | -33.99 | -53.15 | -20.25 | 360 | 274/277/276 | 77/79/81 | 0 |
| thinking: B vs A | combined | pass@1 | thinking/B | thinking/A | 0.7975 | 0.1999 | 0.5977 | 0.5605 | 0.6367 | 512 | 405/411/409 | 102/101/104 | 0 |
| thinking: B vs A | combined | tokens per correct | thinking/B | thinking/A | 6241 | 1.179e+04 | -5550 | -7813 | -3848 | 512 | 405/411/409 | 102/101/104 | 0 |
| thinking: B vs A | combined | generated tokens per correct | thinking/B | thinking/A | 5797 | 1.096e+04 | -5161 | -7285 | -3565 | 512 | 405/411/409 | 102/101/104 | 0 |
| thinking: B vs A | combined | seconds per correct | thinking/B | thinking/A | 53.4 | 102.9 | -49.46 | -69.24 | -34.56 | 512 | 405/411/409 | 102/101/104 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1842 | 0.9079 | -0.7237 | -0.7873 | -0.6535 | 152 | 28/28/28 | 139/137/138 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3338 | -3338 | -3730 | -2999 | 152 | 28/28/28 | 139/137/138 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3129 | -3129 | -3511 | -2799 | 152 | 28/28/28 | 139/137/138 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | 4.885 | 29.26 | -24.37 | -27.61 | -21.02 | 152 | 28/28/28 | 139/137/138 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2722 | 0.9019 | -0.6296 | -0.6787 | -0.5787 | 360 | 98/98/98 | 320/323/331 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3022 | -3022 | -3283 | -2780 | 360 | 98/98/98 | 320/323/331 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 2813 | -2813 | -3069 | -2577 | 360 | 98/98/98 | 320/323/331 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.361 | 26.71 | -23.35 | -25.69 | -21.19 | 360 | 98/98/98 | 320/323/331 | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2461 | 0.9036 | -0.6576 | -0.6966 | -0.6178 | 512 | 126/126/126 | 459/460/469 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3116 | -3116 | -3320 | -2913 | 512 | 126/126/126 | 459/460/469 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 2907 | -2907 | -3106 | -2708 | 512 | 126/126/126 | 459/460/469 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.7 | 27.47 | -23.77 | -25.55 | -21.94 | 512 | 126/126/126 | 459/460/469 | 0 |

## RQ3: thinking and few-shot against baseline and each other

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.7149 | 0.7566 | -0.04167 | -0.08991 | 0.008772 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1953 | 701.2 | 1252 | 1122 | 1418 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 190.6 | 347.2 | -156.6 | -190.5 | -128 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 3.083 | 4.008 | -0.9248 | -1.263 | -0.6151 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.6694 | 0.6731 | -0.003704 | -0.03148 | 0.025 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 1867 | 411.7 | 1455 | 1361 | 1569 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 181.7 | 209.7 | -27.94 | -37.88 | -18.92 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 3.116 | 2.938 | 0.1774 | 0.02722 | 0.3262 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.6829 | 0.6979 | -0.01497 | -0.03971 | 0.009115 | 512 | 356/347/346 | 351/355/366 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 1894 | 505 | 1389 | 1302 | 1481 | 512 | 356/347/346 | 351/355/366 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 184.5 | 254 | -69.52 | -82.78 | -57.51 | 512 | 356/347/346 | 351/355/366 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 3.106 | 3.283 | -0.1777 | -0.3322 | -0.03265 | 512 | 356/347/346 | 351/355/366 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.8925 | 0.7566 | 0.136 | 0.0767 | 0.2039 | 152 | 134/135/138 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 4182 | 701.2 | 3481 | 2987 | 4050 | 152 | 134/135/138 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 3887 | 347.2 | 3540 | 3037 | 4111 | 152 | 134/135/138 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 36.35 | 4.008 | 32.34 | 27.56 | 37.94 | 152 | 134/135/138 | 115/112/118 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7648 | 0.6731 | 0.09167 | 0.05646 | 0.1269 | 360 | 272/275/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3620 | 411.7 | 3208 | 2873 | 3606 | 360 | 272/275/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3447 | 209.7 | 3238 | 2906 | 3641 | 360 | 272/275/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 31.95 | 2.938 | 29.02 | 25.88 | 32.76 | 360 | 272/275/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.8027 | 0.6979 | 0.1048 | 0.0742 | 0.1354 | 512 | 406/410/417 | 351/355/366 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 3806 | 505 | 3301 | 3009 | 3600 | 512 | 406/410/417 | 351/355/366 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3592 | 254 | 3338 | 3043 | 3642 | 512 | 406/410/417 | 351/355/366 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 33.4 | 3.283 | 30.12 | 27.31 | 33.01 | 512 | 406/410/417 | 351/355/366 | 0 |
| C0: thinking vs few-shot | humaneval | pass@1 | thinking/C0 | few-shot/C0 | 0.8925 | 0.7149 | 0.1776 | 0.1162 | 0.2478 | 152 | 134/135/138 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | tokens per correct | thinking/C0 | few-shot/C0 | 4182 | 1953 | 2230 | 1742 | 2763 | 152 | 134/135/138 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | generated tokens per correct | thinking/C0 | few-shot/C0 | 3887 | 190.6 | 3696 | 3187 | 4276 | 152 | 134/135/138 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | seconds per correct | thinking/C0 | few-shot/C0 | 36.35 | 3.083 | 33.27 | 28.39 | 38.98 | 152 | 134/135/138 | 110/107/109 | 0 |
| C0: thinking vs few-shot | mbpp | pass@1 | thinking/C0 | few-shot/C0 | 0.7648 | 0.6694 | 0.09537 | 0.06019 | 0.1296 | 360 | 272/275/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | tokens per correct | thinking/C0 | few-shot/C0 | 3620 | 1867 | 1753 | 1446 | 2105 | 360 | 272/275/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | generated tokens per correct | thinking/C0 | few-shot/C0 | 3447 | 181.7 | 3266 | 2931 | 3664 | 360 | 272/275/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | seconds per correct | thinking/C0 | few-shot/C0 | 31.95 | 3.116 | 28.84 | 25.71 | 32.59 | 360 | 272/275/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | combined | pass@1 | thinking/C0 | few-shot/C0 | 0.8027 | 0.6829 | 0.1198 | 0.08724 | 0.153 | 512 | 406/410/417 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | tokens per correct | thinking/C0 | few-shot/C0 | 3806 | 1894 | 1912 | 1650 | 2186 | 512 | 406/410/417 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | generated tokens per correct | thinking/C0 | few-shot/C0 | 3592 | 184.5 | 3408 | 3111 | 3713 | 512 | 406/410/417 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | seconds per correct | thinking/C0 | few-shot/C0 | 33.4 | 3.106 | 30.3 | 27.5 | 33.21 | 512 | 406/410/417 | 356/347/346 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.1579 | 0.1118 | 0.04605 | 0.008772 | 0.08772 | 152 | 24/23/25 | 17/16/18 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 7230 | 3651 | 3579 | 1934 | 6049 | 152 | 24/23/25 | 17/16/18 | 0 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 493.9 | 1542 | -1048 | -1918 | -649.9 | 152 | 24/23/25 | 17/16/18 | 0 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 11.65 | 21.6 | -9.95 | -20.53 | -4.844 | 152 | 24/23/25 | 17/16/18 | 0 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | 0.1991 | 0.2037 | -0.00463 | -0.02965 | 0.02315 | 360 | 70/72/73 | 74/70/76 | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | 5218 | 1181 | 4038 | 3311 | 5034 | 360 | 70/72/73 | 74/70/76 | 0 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | 343.9 | 477.3 | -133.4 | -203.6 | -80.37 | 360 | 70/72/73 | 74/70/76 | 0 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | 8.969 | 8.71 | 0.2599 | -0.9709 | 1.49 | 360 | 70/72/73 | 74/70/76 | 0 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.1868 | 0.1764 | 0.01042 | -0.01302 | 0.03257 | 512 | 94/95/98 | 91/86/94 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 5722 | 1645 | 4077 | 3388 | 4990 | 512 | 94/95/98 | 91/86/94 | 0 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 381.4 | 677.4 | -295.9 | -406.4 | -217.8 | 512 | 94/95/98 | 91/86/94 | 0 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 9.64 | 11.13 | -1.493 | -3.024 | -0.1729 | 512 | 94/95/98 | 91/86/94 | 0 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.1535 | 0.1118 | 0.04167 | -0.004386 | 0.08991 | 152 | 25/22/23 | 17/16/18 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 1.838e+04 | 3651 | 1.473e+04 | 9995 | 2.304e+04 | 152 | 25/22/23 | 17/16/18 | 0 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 1.687e+04 | 1542 | 1.533e+04 | 1.071e+04 | 2.363e+04 | 152 | 25/22/23 | 17/16/18 | 0 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 158.2 | 21.6 | 136.6 | 93.94 | 212.4 | 152 | 25/22/23 | 17/16/18 | 0 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | 0.2194 | 0.2037 | 0.01574 | -0.01296 | 0.04444 | 360 | 77/79/81 | 74/70/76 | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | 9874 | 1181 | 8693 | 7064 | 1.086e+04 | 360 | 77/79/81 | 74/70/76 | 0 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | 9239 | 477.3 | 8762 | 7155 | 1.093e+04 | 360 | 77/79/81 | 74/70/76 | 0 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | 86.76 | 8.71 | 78.05 | 63.36 | 97.9 | 360 | 77/79/81 | 74/70/76 | 0 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.1999 | 0.1764 | 0.02344 | -0.001953 | 0.04818 | 512 | 102/101/104 | 91/86/94 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 1.179e+04 | 1645 | 1.015e+04 | 8418 | 1.236e+04 | 512 | 102/101/104 | 91/86/94 | 0 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 1.096e+04 | 677.4 | 1.028e+04 | 8584 | 1.248e+04 | 512 | 102/101/104 | 91/86/94 | 0 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 102.9 | 11.13 | 91.72 | 76.16 | 111.6 | 512 | 102/101/104 | 91/86/94 | 0 |
| A: thinking vs few-shot | humaneval | pass@1 | thinking/A | few-shot/A | 0.1535 | 0.1579 | -0.004386 | -0.05269 | 0.04386 | 152 | 25/22/23 | 24/23/25 | 0 |
| A: thinking vs few-shot | humaneval | tokens per correct | thinking/A | few-shot/A | 1.838e+04 | 7230 | 1.115e+04 | 6639 | 1.882e+04 | 152 | 25/22/23 | 24/23/25 | 0 |
| A: thinking vs few-shot | humaneval | generated tokens per correct | thinking/A | few-shot/A | 1.687e+04 | 493.9 | 1.637e+04 | 1.155e+04 | 2.505e+04 | 152 | 25/22/23 | 24/23/25 | 0 |
| A: thinking vs few-shot | humaneval | seconds per correct | thinking/A | few-shot/A | 158.2 | 11.65 | 146.6 | 102.4 | 227 | 152 | 25/22/23 | 24/23/25 | 0 |
| A: thinking vs few-shot | mbpp | pass@1 | thinking/A | few-shot/A | 0.2194 | 0.1991 | 0.02037 | -0.01111 | 0.05093 | 360 | 77/79/81 | 70/72/73 | 0 |
| A: thinking vs few-shot | mbpp | tokens per correct | thinking/A | few-shot/A | 9874 | 5218 | 4655 | 3249 | 6457 | 360 | 77/79/81 | 70/72/73 | 0 |
| A: thinking vs few-shot | mbpp | generated tokens per correct | thinking/A | few-shot/A | 9239 | 343.9 | 8896 | 7276 | 1.107e+04 | 360 | 77/79/81 | 70/72/73 | 0 |
| A: thinking vs few-shot | mbpp | seconds per correct | thinking/A | few-shot/A | 86.76 | 8.969 | 77.79 | 63.14 | 97.68 | 360 | 77/79/81 | 70/72/73 | 0 |
| A: thinking vs few-shot | combined | pass@1 | thinking/A | few-shot/A | 0.1999 | 0.1868 | 0.01302 | -0.01564 | 0.04038 | 512 | 102/101/104 | 94/95/98 | 0 |
| A: thinking vs few-shot | combined | tokens per correct | thinking/A | few-shot/A | 1.179e+04 | 5722 | 6069 | 4522 | 8014 | 512 | 102/101/104 | 94/95/98 | 0 |
| A: thinking vs few-shot | combined | generated tokens per correct | thinking/A | few-shot/A | 1.096e+04 | 381.4 | 1.058e+04 | 8856 | 1.282e+04 | 512 | 102/101/104 | 94/95/98 | 0 |
| A: thinking vs few-shot | combined | seconds per correct | thinking/A | few-shot/A | 102.9 | 9.64 | 93.21 | 77.5 | 113.5 | 512 | 102/101/104 | 94/95/98 | 0 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.6908 | 0.6798 | 0.01096 | -0.04825 | 0.06798 | 152 | 105/104/106 | 106/104/100 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 3338 | 1072 | 2267 | 2016 | 2580 | 152 | 105/104/106 | 106/104/100 | 0 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 290.3 | 437.5 | -147.2 | -187.4 | -112.8 | 152 | 105/104/106 | 106/104/100 | 0 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 4.821 | 5.774 | -0.9531 | -1.517 | -0.4401 | 152 | 105/104/106 | 106/104/100 | 0 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.6565 | 0.6574 | -0.0009259 | -0.03704 | 0.03611 | 360 | 236/237/236 | 237/237/236 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 3399 | 899.1 | 2500 | 2286 | 2740 | 360 | 236/237/236 | 237/237/236 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 343.4 | 390.5 | -47.07 | -149.5 | 48.4 | 360 | 236/237/236 | 237/237/236 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 5.603 | 5.574 | 0.02924 | -1.052 | 1.091 | 360 | 236/237/236 | 237/237/236 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.6667 | 0.6641 | 0.002604 | -0.02799 | 0.03452 | 512 | 341/341/342 | 343/341/336 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 3381 | 951.6 | 2429 | 2246 | 2622 | 512 | 341/341/342 | 343/341/336 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 327 | 404.8 | -77.8 | -147.5 | -5.459 | 512 | 341/341/342 | 343/341/336 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 5.362 | 5.635 | -0.2729 | -1.021 | 0.5038 | 512 | 341/341/342 | 343/341/336 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.8728 | 0.6798 | 0.193 | 0.1338 | 0.2566 | 152 | 131/134/133 | 106/104/100 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 6413 | 1072 | 5341 | 4686 | 6094 | 152 | 131/134/133 | 106/104/100 | 0 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 5929 | 437.5 | 5491 | 4831 | 6257 | 152 | 131/134/133 | 106/104/100 | 0 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 54.68 | 5.774 | 48.9 | 42.67 | 56.12 | 152 | 131/134/133 | 106/104/100 | 0 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.7657 | 0.6574 | 0.1083 | 0.0713 | 0.1454 | 360 | 274/277/276 | 237/237/236 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 6158 | 899.1 | 5258 | 4789 | 5812 | 360 | 274/277/276 | 237/237/236 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 5733 | 390.5 | 5342 | 4868 | 5902 | 360 | 274/277/276 | 237/237/236 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 52.77 | 5.574 | 47.2 | 42.88 | 52.28 | 360 | 274/277/276 | 237/237/236 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.7975 | 0.6641 | 0.1335 | 0.1016 | 0.1654 | 512 | 405/411/409 | 343/341/336 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 6241 | 951.6 | 5289 | 4861 | 5697 | 512 | 405/411/409 | 343/341/336 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 5797 | 404.8 | 5392 | 4962 | 5806 | 512 | 405/411/409 | 343/341/336 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 53.4 | 5.635 | 47.76 | 43.78 | 51.56 | 512 | 405/411/409 | 343/341/336 | 0 |
| B: thinking vs few-shot | humaneval | pass@1 | thinking/B | few-shot/B | 0.8728 | 0.6908 | 0.182 | 0.1206 | 0.25 | 152 | 131/134/133 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | tokens per correct | thinking/B | few-shot/B | 6413 | 3338 | 3074 | 2450 | 3779 | 152 | 131/134/133 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B | few-shot/B | 5929 | 290.3 | 5638 | 4964 | 6408 | 152 | 131/134/133 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | seconds per correct | thinking/B | few-shot/B | 54.68 | 4.821 | 49.85 | 43.64 | 57.14 | 152 | 131/134/133 | 105/104/106 | 0 |
| B: thinking vs few-shot | mbpp | pass@1 | thinking/B | few-shot/B | 0.7657 | 0.6565 | 0.1093 | 0.07312 | 0.1491 | 360 | 274/277/276 | 236/237/236 | 0 |
| B: thinking vs few-shot | mbpp | tokens per correct | thinking/B | few-shot/B | 6158 | 3399 | 2758 | 2327 | 3216 | 360 | 274/277/276 | 236/237/236 | 0 |
| B: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B | few-shot/B | 5733 | 343.4 | 5389 | 4908 | 5951 | 360 | 274/277/276 | 236/237/236 | 0 |
| B: thinking vs few-shot | mbpp | seconds per correct | thinking/B | few-shot/B | 52.77 | 5.603 | 47.17 | 42.75 | 52.24 | 360 | 274/277/276 | 236/237/236 | 0 |
| B: thinking vs few-shot | combined | pass@1 | thinking/B | few-shot/B | 0.7975 | 0.6667 | 0.1309 | 0.09766 | 0.1641 | 512 | 405/411/409 | 341/341/342 | 0 |
| B: thinking vs few-shot | combined | tokens per correct | thinking/B | few-shot/B | 6241 | 3381 | 2860 | 2475 | 3232 | 512 | 405/411/409 | 341/341/342 | 0 |
| B: thinking vs few-shot | combined | generated tokens per correct | thinking/B | few-shot/B | 5797 | 327 | 5470 | 5054 | 5892 | 512 | 405/411/409 | 341/341/342 | 0 |
| B: thinking vs few-shot | combined | seconds per correct | thinking/B | few-shot/B | 53.4 | 5.362 | 48.03 | 44.17 | 51.97 | 512 | 405/411/409 | 341/341/342 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7675 | 0.8092 | -0.04167 | -0.09649 | 0.01316 | 152 | 118/117/115 | 126/121/122 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1521 | 392.9 | 1129 | 1033 | 1256 | 152 | 118/117/115 | 126/121/122 | 0 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 162.4 | 153.1 | 9.288 | -1.646 | 20.47 | 152 | 118/117/115 | 126/121/122 | 0 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.166 | 2.824 | 0.3428 | 0.1467 | 0.5492 | 152 | 118/117/115 | 126/121/122 | 0 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.8444 | 0.8093 | 0.03519 | 0.003704 | 0.06852 | 360 | 303/301/308 | 293/292/289 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1455 | 415.5 | 1040 | 935.1 | 1176 | 360 | 303/301/308 | 293/292/289 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 221.8 | 177.8 | 43.99 | -47.88 | 167.7 | 360 | 303/301/308 | 293/292/289 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.031 | 3.432 | 0.5982 | -0.3715 | 1.874 | 360 | 303/301/308 | 293/292/289 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.8216 | 0.8092 | 0.01237 | -0.01434 | 0.03973 | 512 | 421/418/423 | 419/413/411 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1474 | 408.7 | 1065 | 983.9 | 1172 | 512 | 421/418/423 | 419/413/411 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 205.4 | 170.4 | 35.06 | -28.16 | 127.9 | 512 | 421/418/423 | 419/413/411 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.792 | 3.251 | 0.5413 | -0.1092 | 1.519 | 512 | 421/418/423 | 419/413/411 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.9079 | 0.8092 | 0.09868 | 0.04819 | 0.1535 | 152 | 139/137/138 | 126/121/122 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3338 | 392.9 | 2945 | 2622 | 3320 | 152 | 139/137/138 | 126/121/122 | 0 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3129 | 153.1 | 2976 | 2653 | 3349 | 152 | 139/137/138 | 126/121/122 | 0 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 29.26 | 2.824 | 26.43 | 23.47 | 29.85 | 152 | 139/137/138 | 126/121/122 | 0 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.9019 | 0.8093 | 0.09259 | 0.05926 | 0.1269 | 360 | 320/323/331 | 293/292/289 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3022 | 415.5 | 2606 | 2372 | 2860 | 360 | 320/323/331 | 293/292/289 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 2813 | 177.8 | 2635 | 2398 | 2889 | 360 | 320/323/331 | 293/292/289 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 26.71 | 3.432 | 23.28 | 21.1 | 25.68 | 360 | 320/323/331 | 293/292/289 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.9036 | 0.8092 | 0.0944 | 0.06641 | 0.1243 | 512 | 459/460/469 | 419/413/411 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3116 | 408.7 | 2707 | 2513 | 2903 | 512 | 459/460/469 | 419/413/411 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 2907 | 170.4 | 2737 | 2543 | 2933 | 512 | 459/460/469 | 419/413/411 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 27.47 | 3.251 | 24.22 | 22.41 | 26.04 | 512 | 459/460/469 | 419/413/411 | 0 |
| B_oracle: thinking vs few-shot | humaneval | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.9079 | 0.7675 | 0.1404 | 0.07895 | 0.2039 | 152 | 139/137/138 | 118/117/115 | 0 |
| B_oracle: thinking vs few-shot | humaneval | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3338 | 1521 | 1817 | 1511 | 2162 | 152 | 139/137/138 | 118/117/115 | 0 |
| B_oracle: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3129 | 162.4 | 2967 | 2644 | 3338 | 152 | 139/137/138 | 118/117/115 | 0 |
| B_oracle: thinking vs few-shot | humaneval | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 29.26 | 3.166 | 26.09 | 23.13 | 29.48 | 152 | 139/137/138 | 118/117/115 | 0 |
| B_oracle: thinking vs few-shot | mbpp | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.9019 | 0.8444 | 0.05741 | 0.0287 | 0.08704 | 360 | 320/323/331 | 303/301/308 | 0 |
| B_oracle: thinking vs few-shot | mbpp | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3022 | 1455 | 1566 | 1316 | 1822 | 360 | 320/323/331 | 303/301/308 | 0 |
| B_oracle: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 2813 | 221.8 | 2591 | 2334 | 2850 | 360 | 320/323/331 | 303/301/308 | 0 |
| B_oracle: thinking vs few-shot | mbpp | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 26.71 | 4.031 | 22.68 | 20.24 | 25.12 | 360 | 320/323/331 | 303/301/308 | 0 |
| B_oracle: thinking vs few-shot | combined | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.9036 | 0.8216 | 0.08203 | 0.05469 | 0.11 | 512 | 459/460/469 | 421/418/423 | 0 |
| B_oracle: thinking vs few-shot | combined | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3116 | 1474 | 1643 | 1447 | 1830 | 512 | 459/460/469 | 421/418/423 | 0 |
| B_oracle: thinking vs few-shot | combined | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 2907 | 205.4 | 2702 | 2500 | 2899 | 512 | 459/460/469 | 421/418/423 | 0 |
| B_oracle: thinking vs few-shot | combined | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 27.47 | 3.792 | 23.68 | 21.77 | 25.53 | 512 | 459/460/469 | 421/418/423 | 0 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0.2461 |  | 0 |  |  | 512 | 126/126/126 |  |  |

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
| 2048 | baseline | C0 | 0.6979 | 351/355/366 | 491.5 | 240.6 | 3.147 | 0.000651 |
| 2048 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 2048 | baseline | B | 0.6641 | 343/341/336 | 895.3 | 348.5 | 5.063 | 0.001302 |
| 2048 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | baseline | B_oracle | 0.8092 | 419/413/411 | 374.3 | 136 | 2.9 | 0.001953 |
| 2048 | few-shot | C0 | 0.6829 | 356/347/346 | 1880 | 171.1 | 2.967 | 0.000651 |
| 2048 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 2048 | few-shot | B | 0.6667 | 341/341/342 | 3325 | 271 | 4.784 | 0.001302 |
| 2048 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | few-shot | B_oracle | 0.8216 | 421/418/423 | 1406 | 137.4 | 3.089 | 0.003906 |
| 2048 | thinking | C0 | 0.4355 | 228/213/228 | 4215 | 3821 | 34.72 | 0.5091 |
| 2048 | thinking | A | 0.151 | 70/79/83 | 1.07e+04 | 9589 | 88.42 | 0.3385 |
| 2048 | thinking | B | 0.3776 | 182/196/202 | 7162 | 6417 | 58.08 | 0.3429 |
| 2048 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | thinking | B_oracle | 0.4674 | 236/244/238 | 3924 | 3520 | 32.95 | 0.5182 |
| 4096 | baseline | C0 | 0.6979 | 351/355/366 | 493.4 | 242.5 | 3.167 | 0.000651 |
| 4096 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 4096 | baseline | B | 0.6641 | 343/341/336 | 903.3 | 356.6 | 5.145 | 0.001302 |
| 4096 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | baseline | B_oracle | 0.8092 | 419/413/411 | 379.2 | 140.9 | 2.951 | 0.001953 |
| 4096 | few-shot | C0 | 0.6829 | 356/347/346 | 1882 | 173 | 2.987 | 0.000651 |
| 4096 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 4096 | few-shot | B | 0.6667 | 341/341/342 | 3333 | 279 | 4.866 | 0.001302 |
| 4096 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | few-shot | B_oracle | 0.8216 | 421/418/423 | 1415 | 147.1 | 3.189 | 0.003906 |
| 4096 | thinking | C0 | 0.6764 | 340/345/354 | 3704 | 3451 | 31.67 | 0.2038 |
| 4096 | thinking | A | 0.1875 | 96/98/94 | 1.083e+04 | 9945 | 92.4 | 0.1172 |
| 4096 | thinking | B | 0.6673 | 348/345/332 | 6033 | 5543 | 50.6 | 0.1148 |
| 4096 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | thinking | B_oracle | 0.7617 | 392/390/388 | 3309 | 3061 | 28.76 | 0.1816 |
| 8192 | baseline | C0 | 0.6979 | 351/355/366 | 497.3 | 246.3 | 3.205 | 0.000651 |
| 8192 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 8192 | baseline | B | 0.6641 | 343/341/336 | 919.4 | 372.7 | 5.308 | 0.001302 |
| 8192 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | baseline | B_oracle | 0.8092 | 419/413/411 | 389.1 | 150.7 | 3.051 | 0.001953 |
| 8192 | few-shot | C0 | 0.6829 | 356/347/346 | 1886 | 176.8 | 3.026 | 0.000651 |
| 8192 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 8192 | few-shot | B | 0.6667 | 341/341/342 | 3349 | 295 | 5.031 | 0.001302 |
| 8192 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | few-shot | B_oracle | 0.8216 | 421/418/423 | 1435 | 166.5 | 3.39 | 0.003906 |
| 8192 | thinking | C0 | 0.7845 | 396/400/409 | 3716 | 3498 | 32.37 | 0.03906 |
| 8192 | thinking | A | 0.1966 | 100/100/102 | 1.152e+04 | 1.068e+04 | 99.79 | 0.02604 |
| 8192 | thinking | B | 0.7799 | 397/403/398 | 6098 | 5651 | 51.89 | 0.02045 |
| 8192 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | thinking | B_oracle | 0.8945 | 456/456/462 | 3110 | 2899 | 27.37 | 0.01432 |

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
| B | thinking | 21 | 5714 | 3610 | 0.7143 | 0.6905 |
| BO | thinking | 41 | 4749 | 3960 | 0.8415 | 0.7805 |

### Region categories and inline Python

A quotation only copies the prompt and is not a draft. An edited copy is mostly copied with some lines changed, and a new draft copies nothing; both are drafts. Inline counts are exploratory and never make a trace a draft: a fragment in the prompt is referenced, clear Python elsewhere is new, and a fragment valid in both languages is ambiguous.

| kind | config | traces | quotation_regions | edited_copy_regions | new_draft_regions | edited_copy_tokens | new_draft_tokens | inline_referenced | inline_new | inline_ambiguous | traces_with_inline_new |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 | thinking | 1536 | 0 | 0 | 27 | 0 | 815 | 1487 | 116 | 21639 | 50 |
| B | thinking | 1529 | 143 | 21 | 14 | 933 | 343 | 11739 | 2897 | 9139 | 262 |
| BO | thinking | 1536 | 363 | 43 | 27 | 1713 | 622 | 14855 | 2171 | 10663 | 356 |
