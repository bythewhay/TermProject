# Analysis summary

**Header-fix sensitivity check, not the scoring track:** every program that failed to compile takes its outcome and times from `study header-check`, which compiled it again with `#include <bits/stdc++.h>` first.

Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3. Runs: 1, 2, 3. 512 tasks, 23040 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Tokens of a correct attempt is the mean over a run's solved attempts alone, failures left out. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens of a correct attempt (total) | tokens of a correct attempt (total), per run | tokens of a correct attempt (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 152 | 115/112/118 | 0.7566 | 0.7566; 0.7368; 0.7763 | 0.7368 to 0.7763 | 701.2 | 699.5; 722.2; 681.9 | 681.9 to 722.2 | 499.1 | 498; 498.4; 500.8 | 498 to 500.8 | 347.2 | 345.7; 358.9; 337.1 | 337.1 to 358.9 | 4.008 | 3.993; 4.131; 3.898 | 3.898 to 4.131 | 2.424 | 2.415; 2.443; 2.415 | 2.415 to 2.443 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 360 | 236/242/246 | 0.6704 | 0.6556; 0.6722; 0.6833 | 0.6556 to 0.6833 | 413.4 | 399.9; 456.7; 383.5 | 383.5 to 456.7 | 246.9 | 247.3; 246.8; 246.5 | 246.5 to 247.3 | 210.5 | 192.5; 254.5; 184.6 | 184.6 to 254.5 | 2.953 | 2.773; 3.406; 2.68 | 2.68 to 3.406 | 1.375 | 1.224; 1.677; 1.225 | 1.224 to 1.677 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| baseline | C0 | combined | 512 | 351/354/364 | 0.696 | 0.6855; 0.6914; 0.7109 | 0.6855 to 0.7109 | 506.4 | 498.1; 540.7; 480.3 | 480.3 to 540.7 | 328.3 | 329.4; 326.4; 329 | 326.4 to 329.4 | 254.7 | 242.7; 287.5; 234 | 234 to 287.5 | 3.294 | 3.173; 3.636; 3.075 | 3.075 to 3.636 | 1.687 | 1.577; 1.904; 1.578 | 1.577 to 1.904 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |
| baseline | A | humaneval | 152 | 17/16/18 | 0.1118 | 0.1118; 0.1053; 0.1184 | 0.1053 to 0.1184 | 3651 | 3662; 3865; 3426 | 3426 to 3865 | 355.3 | 361; 354.3; 350.7 | 350.7 to 361 | 1542 | 1558; 1629; 1438 | 1438 to 1629 | 21.6 | 21.68; 22.82; 20.31 | 20.31 to 22.82 | 2.984 | 2.999; 2.977; 2.977 | 2.977 to 2.999 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | mbpp | 360 | 74/70/76 | 0.2037 | 0.2056; 0.1944; 0.2111 | 0.1944 to 0.2111 | 1181 | 1168; 1233; 1140 | 1140 to 1233 | 221.5 | 222.2; 219.9; 222.3 | 219.9 to 222.3 | 477.3 | 472.4; 497.1; 462.4 | 462.4 to 497.1 | 8.71 | 8.599; 9.098; 8.431 | 8.431 to 9.098 | 2.33 | 2.321; 2.334; 2.335 | 2.321 to 2.335 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | combined | 512 | 91/86/94 | 0.1764 | 0.1777; 0.168; 0.1836 | 0.168 to 0.1836 | 1645 | 1634; 1723; 1578 | 1578 to 1723 | 246.6 | 248.1; 244.9; 246.9 | 244.9 to 248.1 | 677.4 | 675.1; 707.7; 649.3 | 649.3 to 707.7 | 11.13 | 11.04; 11.65; 10.71 | 10.71 to 11.65 | 2.524 | 2.522; 2.525; 2.526 | 2.522 to 2.526 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | humaneval | 152 | 105/102/98 | 0.6689 | 0.6908; 0.6711; 0.6447 | 0.6447 to 0.6908 | 1089 | 1062; 1085; 1122 | 1062 to 1122 | 712.1 | 714.1; 711.9; 710.3 | 710.3 to 714.1 | 444.8 | 437.6; 442.1; 454.6 | 437.6 to 454.6 | 5.883 | 5.721; 5.81; 6.117 | 5.721 to 6.117 | 3.625 | 3.661; 3.618; 3.594 | 3.594 to 3.661 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | mbpp | 360 | 229/230/229 | 0.637 | 0.6361; 0.6389; 0.6361 | 0.6361 to 0.6389 | 927.8 | 837.5; 1040; 905.4 | 837.5 to 1040 | 507.7 | 505.5; 507.3; 510.2 | 505.5 to 510.2 | 402.8 | 311.4; 517.4; 379.6 | 311.4 to 517.4 | 5.768 | 4.841; 6.914; 5.55 | 4.841 to 6.914 | 3.345 | 2.736; 4.104; 3.194 | 2.736 to 4.104 | 0.001852 | 0; 0.004167; 0.001389 | 0 to 0.004167 |
| baseline | B | combined | 512 | 334/332/327 | 0.6465 | 0.6523; 0.6484; 0.6387 | 0.6387 to 0.6523 | 977.4 | 907.9; 1054; 970.3 | 907.9 to 1054 | 570.5 | 571.1; 570.2; 570.2 | 570.2 to 571.1 | 415.8 | 351.1; 494.3; 402.1 | 351.1 to 494.3 | 5.804 | 5.118; 6.575; 5.72 | 5.118 to 6.575 | 3.428 | 3.01; 3.96; 3.313 | 3.01 to 3.96 | 0.001302 | 0; 0.00293; 0.0009766 | 0 to 0.00293 |
| baseline | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 152 | 125/120/121 | 0.8026 | 0.8224; 0.7895; 0.7961 | 0.7895 to 0.8224 | 396.2 | 386.9; 402.9; 398.6 | 386.9 to 402.9 | 310.8 | 313.8; 309; 309.7 | 309 to 313.8 | 154.4 | 151; 157.2; 154.9 | 151 to 157.2 | 2.849 | 2.783; 2.896; 2.867 | 2.783 to 2.896 | 2.023 | 2.019; 2.04; 2.011 | 2.011 to 2.04 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 360 | 272/271/269 | 0.7519 | 0.7556; 0.7528; 0.7472 | 0.7472 to 0.7556 | 447.3 | 504.9; 445.6; 391.3 | 391.3 to 504.9 | 288.2 | 288.1; 288.1; 288.4 | 288.1 to 288.4 | 191.4 | 250.3; 190; 133.8 | 133.8 to 250.3 | 3.719 | 4.309; 3.699; 3.15 | 3.15 to 4.309 | 2.282 | 2.74; 2.274; 1.833 | 1.833 to 2.74 | 0.002778 | 0.005556; 0.002778; 0 | 0 to 0.005556 |
| baseline | B_oracle | combined | 512 | 397/391/390 | 0.7669 | 0.7754; 0.7637; 0.7617 | 0.7617 to 0.7754 | 431.3 | 467.8; 432.5; 393.6 | 393.6 to 467.8 | 295.2 | 296.2; 294.5; 295 | 294.5 to 296.2 | 179.8 | 219; 179.9; 140.4 | 140.4 to 219 | 3.448 | 3.828; 3.453; 3.062 | 3.062 to 3.828 | 2.205 | 2.526; 2.204; 1.885 | 1.885 to 2.526 | 0.001953 | 0.003906; 0.001953; 0 | 0 to 0.003906 |
| few-shot | C0 | humaneval | 152 | 110/107/109 | 0.7149 | 0.7237; 0.7039; 0.7171 | 0.7039 to 0.7237 | 1953 | 1923; 1986; 1949 | 1923 to 1986 | 1376 | 1377; 1376; 1374 | 1374 to 1377 | 190.6 | 182.5; 196.6; 192.7 | 182.5 to 196.6 | 3.083 | 2.993; 3.154; 3.101 | 2.993 to 3.154 | 1.61 | 1.589; 1.613; 1.629 | 1.589 to 1.629 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 360 | 244/239/236 | 0.6657 | 0.6778; 0.6639; 0.6556 | 0.6556 to 0.6778 | 1877 | 1888; 1860; 1884 | 1860 to 1888 | 1219 | 1219; 1219; 1218 | 1218 to 1219 | 182.8 | 224.1; 160.6; 163.6 | 160.6 to 224.1 | 3.139 | 3.559; 2.902; 2.955 | 2.902 to 3.559 | 1.472 | 1.78; 1.314; 1.323 | 1.314 to 1.78 | 0.0009259 | 0.002778; 0; 0 | 0 to 0.002778 |
| few-shot | C0 | combined | 512 | 354/346/345 | 0.6803 | 0.6914; 0.6758; 0.6738 | 0.6738 to 0.6914 | 1901 | 1899; 1899; 1905 | 1899 to 1905 | 1268 | 1268; 1267; 1267 | 1267 to 1268 | 185.2 | 211.2; 171.7; 172.8 | 171.7 to 211.2 | 3.121 | 3.383; 2.98; 3.001 | 2.98 to 3.383 | 1.513 | 1.723; 1.403; 1.414 | 1.403 to 1.723 | 0.000651 | 0.001953; 0; 0 | 0 to 0.001953 |
| few-shot | A | humaneval | 152 | 24/23/25 | 0.1579 | 0.1579; 0.1513; 0.1645 | 0.1513 to 0.1645 | 7230 | 7223; 7535; 6932 | 6932 to 7535 | 1086 | 1086; 1087; 1085 | 1085 to 1087 | 493.9 | 495; 513.7; 473.1 | 473.1 to 513.7 | 11.65 | 11.66; 12.1; 11.2 | 11.2 to 12.1 | 2.402 | 2.407; 2.4; 2.4 | 2.4 to 2.407 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 360 | 70/72/73 | 0.1991 | 0.1944; 0.2; 0.2028 | 0.1944 to 0.2028 | 5218 | 5341; 5196; 5118 | 5118 to 5341 | 1024 | 1024; 1024; 1024 | 1024 to 1024 | 343.9 | 352.3; 345.2; 334.1 | 334.1 to 352.3 | 8.969 | 9.446; 8.809; 8.654 | 8.654 to 9.446 | 2.329 | 2.379; 2.307; 2.299 | 2.299 to 2.379 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | combined | 512 | 94/95/98 | 0.1868 | 0.1836; 0.1855; 0.1914 | 0.1836 to 0.1914 | 5722 | 5822; 5762; 5581 | 5581 to 5822 | 1040 | 1040; 1039; 1040 | 1039 to 1040 | 381.4 | 388.7; 386; 369.6 | 369.6 to 388.7 | 9.64 | 10.01; 9.605; 9.302 | 9.302 to 10.01 | 2.35 | 2.387; 2.335; 2.329 | 2.329 to 2.387 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 152 | 105/104/106 | 0.6908 | 0.6908; 0.6842; 0.6974 | 0.6842 to 0.6974 | 3338 | 3338; 3374; 3304 | 3304 to 3374 | 2289 | 2294; 2283; 2291 | 2283 to 2294 | 290.3 | 289.4; 296.5; 285.1 | 285.1 to 296.5 | 4.821 | 4.817; 4.888; 4.758 | 4.758 to 4.888 | 3.292 | 3.285; 3.31; 3.28 | 3.28 to 3.31 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 360 | 234/235/233 | 0.65 | 0.65; 0.6528; 0.6472 | 0.6472 to 0.6528 | 3433 | 3411; 3399; 3490 | 3399 to 3490 | 2147 | 2149; 2146; 2145 | 2145 to 2149 | 346.9 | 324.5; 324.5; 391.6 | 324.5 to 391.6 | 5.665 | 5.519; 5.378; 6.096 | 5.378 to 6.096 | 3.609 | 3.51; 3.442; 3.876 | 3.442 to 3.876 | 0.001852 | 0.001389; 0.001389; 0.002778 | 0.001389 to 0.002778 |
| few-shot | B | combined | 512 | 339/339/339 | 0.6621 | 0.6621; 0.6621; 0.6621 | 0.6621 to 0.6621 | 3404 | 3388; 3391; 3432 | 3388 to 3432 | 2191 | 2194; 2188; 2191 | 2188 to 2194 | 329.3 | 313.6; 315.9; 358.3 | 313.6 to 358.3 | 5.403 | 5.302; 5.228; 5.678 | 5.228 to 5.678 | 3.515 | 3.443; 3.403; 3.699 | 3.403 to 3.699 | 0.001302 | 0.0009766; 0.0009766; 0.001953 | 0.0009766 to 0.001953 |
| few-shot | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 152 | 118/117/114 | 0.7654 | 0.7763; 0.7697; 0.75 | 0.75 to 0.7763 | 1526 | 1504; 1519; 1556 | 1504 to 1556 | 1153 | 1154; 1155; 1149 | 1149 to 1155 | 162.9 | 160; 163.7; 165 | 160 to 165 | 3.177 | 3.111; 3.157; 3.262 | 3.111 to 3.262 | 2.254 | 2.241; 2.273; 2.247 | 2.241 to 2.273 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 360 | 282/279/285 | 0.7833 | 0.7833; 0.775; 0.7917 | 0.775 to 0.7917 | 1569 | 1570; 1527; 1610 | 1527 to 1610 | 1134 | 1134; 1135; 1134 | 1134 to 1135 | 239.1 | 240.2; 183; 294.1 | 183 to 294.1 | 4.367 | 4.369; 3.815; 4.915 | 3.815 to 4.915 | 2.954 | 2.958; 2.486; 3.417 | 2.486 to 3.417 | 0.005556 | 0.005556; 0.002778; 0.008333 | 0.002778 to 0.008333 |
| few-shot | B_oracle | combined | 512 | 400/396/399 | 0.778 | 0.7812; 0.7734; 0.7793 | 0.7734 to 0.7812 | 1556 | 1550; 1524; 1594 | 1524 to 1594 | 1140 | 1140; 1141; 1138 | 1138 to 1141 | 217 | 216.5; 177.3; 257.2 | 177.3 to 257.2 | 4.021 | 3.998; 3.621; 4.443 | 3.621 to 4.443 | 2.746 | 2.745; 2.423; 3.07 | 2.423 to 3.07 | 0.003906 | 0.003906; 0.001953; 0.005859 | 0.001953 to 0.005859 |
| thinking | C0 | humaneval | 152 | 134/135/136 | 0.8882 | 0.8816; 0.8882; 0.8947 | 0.8816 to 0.8947 | 4202 | 4225; 4370; 4010 | 4010 to 4370 | 3310 | 3284; 3473; 3171 | 3171 to 3473 | 3905 | 3926; 4073; 3715 | 3715 to 4073 | 36.52 | 36.77; 38.1; 34.7 | 34.7 to 38.1 | 31.78 | 31.78; 33.23; 30.33 | 30.33 to 33.23 | 0.01316 | 0.01316; 0.01974; 0.006579 | 0.006579 to 0.01974 |
| thinking | C0 | mbpp | 360 | 270/273/277 | 0.7593 | 0.75; 0.7583; 0.7694 | 0.75 to 0.7694 | 3647 | 3701; 3704; 3534 | 3534 to 3704 | 2361 | 2327; 2375; 2380 | 2327 to 2380 | 3473 | 3525; 3530; 3363 | 3363 to 3530 | 32.19 | 32.72; 32.72; 31.14 | 31.14 to 32.72 | 23.82 | 23.92; 24.21; 23.34 | 23.34 to 24.21 | 0.006481 | 0.008333; 0.008333; 0.002778 | 0.002778 to 0.008333 |
| thinking | C0 | combined | 512 | 404/408/413 | 0.7975 | 0.7891; 0.7969; 0.8066 | 0.7891 to 0.8066 | 3830 | 3875; 3924; 3691 | 3691 to 3924 | 2674 | 2644; 2738; 2641 | 2641 to 2738 | 3616 | 3658; 3710; 3479 | 3479 to 3710 | 33.62 | 34.06; 34.5; 32.31 | 32.31 to 34.5 | 26.18 | 26.25; 26.88; 25.41 | 25.41 to 26.88 | 0.008464 | 0.009766; 0.01172; 0.003906 | 0.003906 to 0.01172 |
| thinking | A | humaneval | 152 | 25/22/23 | 0.1535 | 0.1645; 0.1447; 0.1513 | 0.1447 to 0.1645 | 1.838e+04 | 1.64e+04; 1.911e+04; 1.963e+04 | 1.64e+04 to 1.963e+04 | 2282 | 2432; 1799; 2614 | 1799 to 2614 | 1.687e+04 | 1.499e+04; 1.751e+04; 1.81e+04 | 1.499e+04 to 1.81e+04 | 158.2 | 140.4; 163.9; 170.3 | 140.4 to 170.3 | 24.77 | 23.66; 24.31; 26.36 | 23.66 to 26.36 | 0.01096 | 0.006579; 0.006579; 0.01974 | 0.006579 to 0.01974 |
| thinking | A | mbpp | 360 | 77/79/81 | 0.2194 | 0.2139; 0.2194; 0.225 | 0.2139 to 0.225 | 9874 | 1.057e+04; 9688; 9360 | 9360 to 1.057e+04 | 1768 | 1924; 1652; 1728 | 1652 to 1924 | 9239 | 9922; 9054; 8742 | 8742 to 9922 | 86.76 | 93.68; 84.71; 81.9 | 81.9 to 93.68 | 19.58 | 20.6; 19.15; 18.99 | 18.99 to 20.6 | 0.001852 | 0.002778; 0.002778; 0 | 0 to 0.002778 |
| thinking | A | combined | 512 | 102/101/104 | 0.1999 | 0.1992; 0.1973; 0.2031 | 0.1973 to 0.2031 | 1.179e+04 | 1.2e+04; 1.174e+04; 1.163e+04 | 1.163e+04 to 1.2e+04 | 1885 | 2048; 1684; 1924 | 1684 to 2048 | 1.096e+04 | 1.117e+04; 1.09e+04; 1.081e+04 | 1.081e+04 to 1.117e+04 | 102.9 | 105.1; 102; 101.5 | 101.5 to 105.1 | 21.12 | 21.51; 20.68; 21.17 | 20.68 to 21.51 | 0.004557 | 0.003906; 0.003906; 0.005859 | 0.003906 to 0.005859 |
| thinking | B | humaneval | 152 | 131/132/132 | 0.8662 | 0.8618; 0.8684; 0.8684 | 0.8618 to 0.8684 | 6462 | 6098; 6515; 6774 | 6098 to 6774 | 4944 | 4650; 5042; 5140 | 4650 to 5140 | 5974 | 5608; 6027; 6289 | 5608 to 6289 | 55.1 | 51.46; 55.53; 58.33 | 51.46 to 58.33 | 47.67 | 44.28; 48.13; 50.61 | 44.28 to 50.61 | 0.007737 | 0.0033; 0.0033; 0.01661 | 0.0033 to 0.01661 |
| thinking | B | mbpp | 360 | 267/270/269 | 0.7463 | 0.7417; 0.75; 0.7472 | 0.7417 to 0.75 | 6318 | 6487; 6242; 6225 | 6225 to 6487 | 4272 | 4385; 4289; 4143 | 4143 to 4385 | 5882 | 6049; 5808; 5790 | 5790 to 6049 | 54.16 | 55.91; 53.36; 53.21 | 53.21 to 55.91 | 40.26 | 41.3; 39.86; 39.61 | 39.61 to 41.3 | 0.001391 | 0.002782; 0.001391; 0 | 0 to 0.002782 |
| thinking | B | combined | 512 | 398/402/401 | 0.7819 | 0.7773; 0.7852; 0.7832 | 0.7773 to 0.7852 | 6365 | 6359; 6332; 6405 | 6332 to 6405 | 4493 | 4472; 4536; 4471 | 4471 to 4536 | 5912 | 5904; 5879; 5954 | 5879 to 5954 | 54.47 | 54.44; 54.07; 54.9 | 54.07 to 54.9 | 42.46 | 42.19; 42.31; 42.88 | 42.19 to 42.88 | 0.003263 | 0.002935; 0.001957; 0.004897 | 0.001957 to 0.004897 |
| thinking | A_oracle | humaneval | 152 | 28/28/28 | 0.1842 | 0.1842; 0.1842; 0.1842 | 0.1842 to 0.1842 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.885 | 4.878; 4.885; 4.891 | 4.878 to 4.891 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 360 | 98/98/98 | 0.2722 | 0.2722; 0.2722; 0.2722 | 0.2722 to 0.2722 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.361 | 3.374; 3.351; 3.359 | 3.351 to 3.374 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 512 | 126/126/126 | 0.2461 | 0.2461; 0.2461; 0.2461 | 0.2461 to 0.2461 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.7 | 3.708; 3.692; 3.699 | 3.692 to 3.708 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 152 | 138/135/136 | 0.8969 | 0.9079; 0.8882; 0.8947 | 0.8882 to 0.9079 | 3379 | 3317; 3413; 3408 | 3317 to 3413 | 2867 | 2877; 2837; 2888 | 2837 to 2888 | 3168 | 3108; 3199; 3196 | 3108 to 3199 | 29.62 | 29.01; 29.89; 29.96 | 29.01 to 29.96 | 26.3 | 26.11; 26.28; 26.5 | 26.11 to 26.5 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 360 | 302/304/310 | 0.8481 | 0.8389; 0.8444; 0.8611 | 0.8389 to 0.8611 | 3213 | 3108; 3244; 3287 | 3108 to 3287 | 2556 | 2458; 2515; 2693 | 2458 to 2693 | 2991 | 2884; 3021; 3068 | 2884 to 3068 | 28.42 | 27.39; 28.76; 29.11 | 27.39 to 29.11 | 23.62 | 22.5; 23.8; 24.57 | 22.5 to 24.57 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| thinking | B_oracle | combined | 512 | 440/439/446 | 0.8626 | 0.8594; 0.8574; 0.8711 | 0.8574 to 0.8711 | 3264 | 3174; 3296; 3324 | 3174 to 3324 | 2652 | 2590; 2614; 2753 | 2590 to 2753 | 3046 | 2954; 3076; 3107 | 2954 to 3107 | 28.79 | 27.9; 29.11; 29.37 | 27.9 to 29.37 | 24.41 | 23.57; 24.53; 25.14 | 23.57 to 25.14 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |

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
| baseline | C0 | 73.1 | 2329 | 0 | 0 | 1118 | 71.49 | 0.04759 | 1.516 | 0 | 0 | 0.7276 | 0.04654 |
| baseline | A | 71.81 | 1543 | 596.8 | 178.7 | 622.3 | 24.8 | 0.04675 | 1.005 | 0.3886 | 0.1164 | 0.4052 | 0.01615 |
| baseline | B | 147.8 | 3590 | 596.8 | 0 | 1428 | 63.78 | 0.09624 | 2.337 | 0.3886 | 0 | 0.9297 | 0.04153 |
| baseline | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| baseline | B_oracle | 76.57 | 1873 | 601.9 | 0 | 1513 | 46.19 | 0.04985 | 1.219 | 0.3918 | 0 | 0.9849 | 0.03007 |
| few-shot | C0 | 411.9 | 1706 | 0 | 0 | 1146 | 83.17 | 0.2682 | 1.111 | 0 | 0 | 0.7459 | 0.05415 |
| few-shot | A | 351.5 | 940.1 | 630.3 | 178.7 | 664.6 | 78.59 | 0.2288 | 0.6121 | 0.4103 | 0.1164 | 0.4327 | 0.05116 |
| few-shot | B | 715.2 | 2998 | 630.3 | 0 | 1151 | 72.18 | 0.4656 | 1.952 | 0.4103 | 0 | 0.7495 | 0.04699 |
| few-shot | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| few-shot | B_oracle | 365.4 | 2408 | 601.9 | 0 | 1430 | 38.54 | 0.2379 | 1.568 | 0.3918 | 0 | 0.9311 | 0.02509 |
| thinking | C0 | 71.51 | 3.994e+04 | 0 | 0 | 1164 | 50.84 | 0.04655 | 26 | 0 | 0 | 0.758 | 0.0331 |
| thinking | A | 70.57 | 3.008e+04 | 623.3 | 177.9 | 626.3 | 71.84 | 0.04594 | 19.58 | 0.4058 | 0.1158 | 0.4077 | 0.04677 |
| thinking | B | 145.7 | 6.331e+04 | 623.3 | 0 | 1337 | 51.55 | 0.09488 | 41.22 | 0.4058 | 0 | 0.8704 | 0.03356 |
| thinking | A_oracle | 0 | 0 | 601.9 | 178.8 | 617.8 | 40.29 | 0 | 0 | 0.3918 | 0.1164 | 0.4022 | 0.02623 |
| thinking | B_oracle | 75.31 | 3.597e+04 | 601.9 | 0 | 1503 | 38.24 | 0.04903 | 23.42 | 0.3918 | 0 | 0.9786 | 0.0249 |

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
| mbpp_724_power_base_sum | mbpp | 45 | failed_test, sanitizer_error, transpiler_rejection | no |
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
| baseline | A | True | True | 271 | 66850 |
| baseline | A | True | False | 923 | 277588 |
| baseline | A | False | False | 342 | 100751 |
| baseline | B | True | True | 977 | 556597 |
| baseline | B | True | False | 217 | 151857 |
| baseline | B | False | True | 16 | 9896 |
| baseline | B | False | False | 326 | 252141 |
| few-shot | A | True | True | 287 | 298350 |
| few-shot | A | True | False | 855 | 915283 |
| few-shot | A | False | False | 394 | 427926 |
| few-shot | B | True | True | 998 | 2184982 |
| few-shot | B | True | False | 144 | 354276 |
| few-shot | B | False | True | 19 | 43106 |
| few-shot | B | False | False | 375 | 879320 |
| thinking | A | True | True | 307 | 579092 |
| thinking | A | True | False | 1011 | 2206373 |
| thinking | A | False | False | 218 | 834000 |
| thinking | B | True | True | 1196 | 5360428 |
| thinking | B | True | False | 122 | 834142 |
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
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6704 | 0.7556 | -0.08519 | -0.1287 | -0.04444 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 413.4 | 317.9 | 95.46 | 52.86 | 158.4 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 210.5 | 128.6 | 81.95 | 49.46 | 138.4 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.867 | 1.132 | 0.735 | 0.4201 | 1.3 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 277.1 | 240.2 | 36.88 | 17.58 | 69.51 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 141.1 | 97.13 | 43.99 | 25.77 | 76.08 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.252 | 0.8554 | 0.3964 | 0.2163 | 0.7186 | 360 | 236/242/246 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.696 | 0.7773 | -0.08138 | -0.1153 | -0.04622 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 506.4 | 372.9 | 133.5 | 96.43 | 182.9 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 254.7 | 153.5 | 101.2 | 74.14 | 142.2 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.249 | 1.353 | 0.8959 | 0.6384 | 1.299 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 352.2 | 289.8 | 62.41 | 44.87 | 88.86 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 177.2 | 119.4 | 57.82 | 41.76 | 82.23 | 512 | 351/354/364 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.564 | 1.052 | 0.5124 | 0.3578 | 0.7565 | 512 | 351/354/364 | 400/396/398 | 0 |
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
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.8882 | 0.9452 | -0.05702 | -0.0943 | -0.02193 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 4202 | 2974 | 1227 | 867 | 1623 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 3905 | 2730 | 1175 | 829.2 | 1555 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 35.64 | 24.66 | 10.98 | 7.581 | 14.65 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 3731 | 2811 | 920.3 | 665.2 | 1191 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3468 | 2580 | 888 | 634.9 | 1156 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 31.65 | 23.3 | 8.346 | 5.803 | 11.03 | 152 | 134/135/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.7593 | 0.8213 | -0.06204 | -0.08889 | -0.03611 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3647 | 2636 | 1011 | 749.6 | 1286 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3473 | 2466 | 1007 | 750.4 | 1277 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 31.21 | 22.01 | 9.197 | 6.782 | 11.77 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2768 | 2164 | 603.7 | 464.1 | 740.6 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2636 | 2025 | 610.8 | 472.2 | 746.6 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 23.69 | 18.07 | 5.613 | 4.259 | 6.952 | 360 | 270/273/277 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7975 | 0.8581 | -0.06055 | -0.08203 | -0.03971 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 3830 | 2746 | 1084 | 868.2 | 1322 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3616 | 2552 | 1063 | 853.4 | 1297 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 32.67 | 22.88 | 9.796 | 7.816 | 12.04 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 3054 | 2356 | 697.7 | 569.6 | 827.9 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2883 | 2190 | 693.1 | 565.9 | 822.2 | 512 | 404/408/413 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 26.05 | 19.63 | 6.425 | 5.179 | 7.701 | 512 | 404/408/413 | 438/443/437 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; B against A; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0.1118 | 0.7566 | -0.6447 | -0.7171 | -0.5657 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | 3651 | 701.2 | 2950 | 1807 | 5379 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | 1542 | 347.2 | 1194 | 701.9 | 2216 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | 21.6 | 4.008 | 17.59 | 10.9 | 31.69 | 152 | 17/16/18 | 115/112/118 | 0 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.2037 | 0.6704 | -0.4667 | -0.5167 | -0.4129 | 360 | 74/70/76 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1181 | 413.4 | 767.2 | 565.6 | 1041 | 360 | 74/70/76 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 477.3 | 210.5 | 266.8 | 172.3 | 382.7 | 360 | 74/70/76 | 236/242/246 | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 8.71 | 2.953 | 5.756 | 4.274 | 7.762 | 360 | 74/70/76 | 236/242/246 | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.1764 | 0.696 | -0.5195 | -0.5651 | -0.4765 | 512 | 91/86/94 | 351/354/364 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 1645 | 506.4 | 1139 | 875.8 | 1512 | 512 | 91/86/94 | 351/354/364 | 0 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 677.4 | 254.7 | 422.6 | 308.6 | 582.2 | 512 | 91/86/94 | 351/354/364 | 0 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 11.13 | 3.294 | 7.838 | 6.124 | 10.31 | 512 | 91/86/94 | 351/354/364 | 0 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.6689 | 0.7566 | -0.08772 | -0.1557 | -0.01968 | 152 | 105/102/98 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 1089 | 701.2 | 388.3 | 291.4 | 505.3 | 152 | 105/102/98 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 444.8 | 347.2 | 97.56 | 50.56 | 150.4 | 152 | 105/102/98 | 115/112/118 | 0 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 5.883 | 4.008 | 1.875 | 1.248 | 2.619 | 152 | 105/102/98 | 115/112/118 | 0 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.637 | 0.6704 | -0.03333 | -0.07317 | 0.01019 | 360 | 229/230/229 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 927.8 | 413.4 | 514.4 | 401.6 | 646.8 | 360 | 229/230/229 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 402.8 | 210.5 | 192.3 | 94.07 | 309.5 | 360 | 229/230/229 | 236/242/246 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 5.768 | 2.953 | 2.815 | 1.787 | 4.032 | 360 | 229/230/229 | 236/242/246 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.6465 | 0.696 | -0.04948 | -0.08335 | -0.01628 | 512 | 334/332/327 | 351/354/364 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 977.4 | 506.4 | 471.1 | 386.9 | 565.4 | 512 | 334/332/327 | 351/354/364 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 415.8 | 254.7 | 161.1 | 94.04 | 240.4 | 512 | 334/332/327 | 351/354/364 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 5.804 | 3.294 | 2.51 | 1.783 | 3.328 | 512 | 334/332/327 | 351/354/364 | 0 |
| baseline: B vs A | humaneval | pass@1 | baseline/B | baseline/A | 0.6689 | 0.1118 | 0.557 | 0.4781 | 0.6294 | 152 | 105/102/98 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | tokens per correct | baseline/B | baseline/A | 1089 | 3651 | -2561 | -4971 | -1428 | 152 | 105/102/98 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | generated tokens per correct | baseline/B | baseline/A | 444.8 | 1542 | -1097 | -2094 | -613.9 | 152 | 105/102/98 | 17/16/18 | 0 |
| baseline: B vs A | humaneval | seconds per correct | baseline/B | baseline/A | 5.883 | 21.6 | -15.72 | -29.69 | -9.052 | 152 | 105/102/98 | 17/16/18 | 0 |
| baseline: B vs A | mbpp | pass@1 | baseline/B | baseline/A | 0.637 | 0.2037 | 0.4333 | 0.3843 | 0.4815 | 360 | 229/230/229 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | tokens per correct | baseline/B | baseline/A | 927.8 | 1181 | -252.8 | -517.9 | -41.35 | 360 | 229/230/229 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | generated tokens per correct | baseline/B | baseline/A | 402.8 | 477.3 | -74.5 | -205.3 | 56.59 | 360 | 229/230/229 | 74/70/76 | 0 |
| baseline: B vs A | mbpp | seconds per correct | baseline/B | baseline/A | 5.768 | 8.71 | -2.941 | -4.887 | -1.201 | 360 | 229/230/229 | 74/70/76 | 0 |
| baseline: B vs A | combined | pass@1 | baseline/B | baseline/A | 0.6465 | 0.1764 | 0.4701 | 0.429 | 0.5091 | 512 | 334/332/327 | 91/86/94 | 0 |
| baseline: B vs A | combined | tokens per correct | baseline/B | baseline/A | 977.4 | 1645 | -667.5 | -1035 | -412.6 | 512 | 334/332/327 | 91/86/94 | 0 |
| baseline: B vs A | combined | generated tokens per correct | baseline/B | baseline/A | 415.8 | 677.4 | -261.5 | -423.5 | -139 | 512 | 334/332/327 | 91/86/94 | 0 |
| baseline: B vs A | combined | seconds per correct | baseline/B | baseline/A | 5.804 | 11.13 | -5.329 | -7.799 | -3.536 | 512 | 334/332/327 | 91/86/94 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1842 | 0.8026 | -0.6184 | -0.693 | -0.5373 | 152 | 28/28/28 | 125/120/121 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 396.2 | -396.2 | -438.2 | -361.4 | 152 | 28/28/28 | 125/120/121 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 154.4 | -154.4 | -175.9 | -136.1 | 152 | 28/28/28 | 125/120/121 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | 4.885 | 2.849 | 2.036 | 0.9139 | 3.972 | 152 | 28/28/28 | 125/120/121 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2722 | 0.7519 | -0.4796 | -0.5343 | -0.4287 | 360 | 98/98/98 | 272/271/269 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 447.3 | -447.3 | -566.7 | -374.6 | 360 | 98/98/98 | 272/271/269 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 191.4 | -191.4 | -303 | -125.6 | 360 | 98/98/98 | 272/271/269 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.361 | 3.719 | -0.358 | -1.564 | 0.5567 | 360 | 98/98/98 | 272/271/269 | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2461 | 0.7669 | -0.5208 | -0.5645 | -0.4785 | 512 | 126/126/126 | 397/391/390 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 431.3 | -431.3 | -508.8 | -378.5 | 512 | 126/126/126 | 397/391/390 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 179.8 | -179.8 | -253.1 | -132.9 | 512 | 126/126/126 | 397/391/390 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.7 | 3.448 | 0.252 | -0.5767 | 1.009 | 512 | 126/126/126 | 397/391/390 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.1579 | 0.7149 | -0.557 | -0.6316 | -0.4759 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 7230 | 1953 | 5277 | 3251 | 8981 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 493.9 | 190.6 | 303.3 | 163.9 | 558.7 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 11.65 | 3.083 | 8.569 | 5.414 | 14.42 | 152 | 24/23/25 | 110/107/109 | 0 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.1991 | 0.6657 | -0.4667 | -0.5185 | -0.4167 | 360 | 70/72/73 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 5218 | 1877 | 3341 | 2497 | 4547 | 360 | 70/72/73 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 343.9 | 182.8 | 161.1 | 85.42 | 246.9 | 360 | 70/72/73 | 244/239/236 | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 8.969 | 3.139 | 5.831 | 4.287 | 7.834 | 360 | 70/72/73 | 244/239/236 | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1868 | 0.6803 | -0.4935 | -0.5378 | -0.4512 | 512 | 94/95/98 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 5722 | 1901 | 3821 | 2973 | 4956 | 512 | 94/95/98 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 381.4 | 185.2 | 196.2 | 129.8 | 277 | 512 | 94/95/98 | 354/346/345 | 0 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 9.64 | 3.121 | 6.518 | 5.055 | 8.416 | 512 | 94/95/98 | 354/346/345 | 0 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.6908 | 0.7149 | -0.02412 | -0.08772 | 0.03734 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 3338 | 1953 | 1386 | 1138 | 1678 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 290.3 | 190.6 | 99.75 | 75.19 | 126.3 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 4.821 | 3.083 | 1.738 | 1.362 | 2.166 | 152 | 105/104/106 | 110/107/109 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.65 | 0.6657 | -0.01574 | -0.05463 | 0.02315 | 360 | 234/235/233 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 3433 | 1877 | 1556 | 1331 | 1820 | 360 | 234/235/233 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 346.9 | 182.8 | 164.1 | 49.12 | 324.6 | 360 | 234/235/233 | 244/239/236 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 5.665 | 3.139 | 2.526 | 1.31 | 4.217 | 360 | 234/235/233 | 244/239/236 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.6621 | 0.6803 | -0.01823 | -0.05143 | 0.01497 | 512 | 339/339/339 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 3404 | 1901 | 1503 | 1320 | 1694 | 512 | 339/339/339 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 329.3 | 185.2 | 144 | 65.01 | 255.3 | 512 | 339/339/339 | 354/346/345 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 5.403 | 3.121 | 2.281 | 1.433 | 3.475 | 512 | 339/339/339 | 354/346/345 | 0 |
| few-shot: B vs A | humaneval | pass@1 | few-shot/B | few-shot/A | 0.6908 | 0.1579 | 0.5329 | 0.4496 | 0.6118 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | tokens per correct | few-shot/B | few-shot/A | 3338 | 7230 | -3892 | -7526 | -1919 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | generated tokens per correct | few-shot/B | few-shot/A | 290.3 | 493.9 | -203.6 | -448.2 | -68.31 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | humaneval | seconds per correct | few-shot/B | few-shot/A | 4.821 | 11.65 | -6.83 | -12.61 | -3.781 | 152 | 105/104/106 | 24/23/25 | 0 |
| few-shot: B vs A | mbpp | pass@1 | few-shot/B | few-shot/A | 0.65 | 0.1991 | 0.4509 | 0.4018 | 0.5009 | 360 | 234/235/233 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | tokens per correct | few-shot/B | few-shot/A | 3433 | 5218 | -1785 | -2937 | -954.2 | 360 | 234/235/233 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | generated tokens per correct | few-shot/B | few-shot/A | 346.9 | 343.9 | 3.008 | -126.4 | 169.7 | 360 | 234/235/233 | 70/72/73 | 0 |
| few-shot: B vs A | mbpp | seconds per correct | few-shot/B | few-shot/A | 5.665 | 8.969 | -3.305 | -5.598 | -1.323 | 360 | 234/235/233 | 70/72/73 | 0 |
| few-shot: B vs A | combined | pass@1 | few-shot/B | few-shot/A | 0.6621 | 0.1868 | 0.4753 | 0.4355 | 0.5182 | 512 | 339/339/339 | 94/95/98 | 0 |
| few-shot: B vs A | combined | tokens per correct | few-shot/B | few-shot/A | 3404 | 5722 | -2318 | -3448 | -1489 | 512 | 339/339/339 | 94/95/98 | 0 |
| few-shot: B vs A | combined | generated tokens per correct | few-shot/B | few-shot/A | 329.3 | 381.4 | -52.13 | -154.3 | 60.44 | 512 | 339/339/339 | 94/95/98 | 0 |
| few-shot: B vs A | combined | seconds per correct | few-shot/B | few-shot/A | 5.403 | 9.64 | -4.237 | -6.151 | -2.641 | 512 | 339/339/339 | 94/95/98 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1842 | 0.7654 | -0.5811 | -0.6558 | -0.5044 | 152 | 28/28/28 | 118/117/114 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1526 | -1526 | -1682 | -1407 | 152 | 28/28/28 | 118/117/114 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 162.9 | -162.9 | -186.5 | -143.3 | 152 | 28/28/28 | 118/117/114 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 4.885 | 3.177 | 1.708 | 0.5561 | 3.668 | 152 | 28/28/28 | 118/117/114 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2722 | 0.7833 | -0.5111 | -0.5639 | -0.4583 | 360 | 98/98/98 | 282/279/285 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1569 | -1569 | -1762 | -1423 | 360 | 98/98/98 | 282/279/285 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 239.1 | -239.1 | -400.2 | -124.2 | 360 | 98/98/98 | 282/279/285 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.361 | 4.367 | -1.006 | -2.715 | 0.2665 | 360 | 98/98/98 | 282/279/285 | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2461 | 0.778 | -0.5319 | -0.5762 | -0.487 | 512 | 126/126/126 | 400/396/399 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1556 | -1556 | -1696 | -1445 | 512 | 126/126/126 | 400/396/399 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 217 | -217 | -330.6 | -134.6 | 512 | 126/126/126 | 400/396/399 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.7 | 4.021 | -0.321 | -1.591 | 0.706 | 512 | 126/126/126 | 400/396/399 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.1535 | 0.8882 | -0.7346 | -0.7939 | -0.6689 | 152 | 25/22/23 | 134/135/136 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 1.838e+04 | 4202 | 1.418e+04 | 9037 | 2.364e+04 | 152 | 25/22/23 | 134/135/136 | 0 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 1.687e+04 | 3905 | 1.296e+04 | 8219 | 2.159e+04 | 152 | 25/22/23 | 134/135/136 | 0 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 158.2 | 36.52 | 121.7 | 76.98 | 203.3 | 152 | 25/22/23 | 134/135/136 | 0 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.2194 | 0.7593 | -0.5398 | -0.587 | -0.4907 | 360 | 77/79/81 | 270/273/277 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 9874 | 3647 | 6227 | 4602 | 8471 | 360 | 77/79/81 | 270/273/277 | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 9239 | 3473 | 5767 | 4227 | 7872 | 360 | 77/79/81 | 270/273/277 | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 86.76 | 32.19 | 54.57 | 40.11 | 74.45 | 360 | 77/79/81 | 270/273/277 | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1999 | 0.7975 | -0.5977 | -0.6381 | -0.5599 | 512 | 102/101/104 | 404/408/413 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.179e+04 | 3830 | 7961 | 6210 | 1.033e+04 | 512 | 102/101/104 | 404/408/413 | 0 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.096e+04 | 3616 | 7342 | 5706 | 9561 | 512 | 102/101/104 | 404/408/413 | 0 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 102.9 | 33.62 | 69.23 | 53.95 | 90.16 | 512 | 102/101/104 | 404/408/413 | 0 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.8662 | 0.8882 | -0.02193 | -0.05702 | 0.01096 | 152 | 131/132/132 | 134/135/136 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 6462 | 4202 | 2260 | 1833 | 2786 | 152 | 131/132/132 | 134/135/136 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 5974 | 3905 | 2069 | 1656 | 2580 | 152 | 131/132/132 | 134/135/136 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 55.1 | 36.52 | 18.58 | 14.51 | 23.55 | 152 | 131/132/132 | 134/135/136 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.7463 | 0.7593 | -0.01296 | -0.03519 | 0.01019 | 360 | 267/270/269 | 270/273/277 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 6318 | 3647 | 2671 | 2341 | 3018 | 360 | 267/270/269 | 270/273/277 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 5882 | 3473 | 2409 | 2093 | 2748 | 360 | 267/270/269 | 270/273/277 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 54.16 | 32.19 | 21.97 | 19.01 | 25.12 | 360 | 267/270/269 | 270/273/277 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.7819 | 0.7975 | -0.01562 | -0.03451 | 0.003255 | 512 | 398/402/401 | 404/408/413 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 6365 | 3830 | 2535 | 2268 | 2828 | 512 | 398/402/401 | 404/408/413 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 5912 | 3616 | 2297 | 2039 | 2578 | 512 | 398/402/401 | 404/408/413 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 54.47 | 33.62 | 20.85 | 18.4 | 23.51 | 512 | 398/402/401 | 404/408/413 | 0 |
| thinking: B vs A | humaneval | pass@1 | thinking/B | thinking/A | 0.8662 | 0.1535 | 0.7127 | 0.6447 | 0.7719 | 152 | 131/132/132 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | tokens per correct | thinking/B | thinking/A | 6462 | 1.838e+04 | -1.192e+04 | -2.136e+04 | -6906 | 152 | 131/132/132 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | generated tokens per correct | thinking/B | thinking/A | 5974 | 1.687e+04 | -1.089e+04 | -1.956e+04 | -6301 | 152 | 131/132/132 | 25/22/23 | 0 |
| thinking: B vs A | humaneval | seconds per correct | thinking/B | thinking/A | 55.1 | 158.2 | -103.1 | -185.2 | -60.05 | 152 | 131/132/132 | 25/22/23 | 0 |
| thinking: B vs A | mbpp | pass@1 | thinking/B | thinking/A | 0.7463 | 0.2194 | 0.5269 | 0.4778 | 0.5732 | 360 | 267/270/269 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | tokens per correct | thinking/B | thinking/A | 6318 | 9874 | -3556 | -5655 | -2017 | 360 | 267/270/269 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | generated tokens per correct | thinking/B | thinking/A | 5882 | 9239 | -3357 | -5336 | -1915 | 360 | 267/270/269 | 77/79/81 | 0 |
| thinking: B vs A | mbpp | seconds per correct | thinking/B | thinking/A | 54.16 | 86.76 | -32.6 | -51.33 | -19.08 | 360 | 267/270/269 | 77/79/81 | 0 |
| thinking: B vs A | combined | pass@1 | thinking/B | thinking/A | 0.7819 | 0.1999 | 0.582 | 0.5449 | 0.6217 | 512 | 398/402/401 | 102/101/104 | 0 |
| thinking: B vs A | combined | tokens per correct | thinking/B | thinking/A | 6365 | 1.179e+04 | -5425 | -7645 | -3724 | 512 | 398/402/401 | 102/101/104 | 0 |
| thinking: B vs A | combined | generated tokens per correct | thinking/B | thinking/A | 5912 | 1.096e+04 | -5045 | -7117 | -3465 | 512 | 398/402/401 | 102/101/104 | 0 |
| thinking: B vs A | combined | seconds per correct | thinking/B | thinking/A | 54.47 | 102.9 | -48.38 | -67.85 | -33.66 | 512 | 398/402/401 | 102/101/104 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1842 | 0.8969 | -0.7127 | -0.7785 | -0.6404 | 152 | 28/28/28 | 138/135/136 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3379 | -3379 | -3782 | -3030 | 152 | 28/28/28 | 138/135/136 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3168 | -3168 | -3559 | -2825 | 152 | 28/28/28 | 138/135/136 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | 4.885 | 29.62 | -24.74 | -28.12 | -21.23 | 152 | 28/28/28 | 138/135/136 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2722 | 0.8481 | -0.5759 | -0.6259 | -0.5222 | 360 | 98/98/98 | 302/304/310 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3213 | -3213 | -3515 | -2939 | 360 | 98/98/98 | 302/304/310 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 2991 | -2991 | -3286 | -2725 | 360 | 98/98/98 | 302/304/310 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.361 | 28.42 | -25.06 | -27.65 | -22.58 | 360 | 98/98/98 | 302/304/310 | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2461 | 0.8626 | -0.6165 | -0.6563 | -0.5749 | 512 | 126/126/126 | 440/439/446 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3264 | -3264 | -3483 | -3042 | 512 | 126/126/126 | 440/439/446 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3046 | -3046 | -3259 | -2829 | 512 | 126/126/126 | 440/439/446 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.7 | 28.79 | -25.09 | -27.02 | -23.12 | 512 | 126/126/126 | 440/439/446 | 0 |

## RQ3: thinking and few-shot against baseline and each other

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.7149 | 0.7566 | -0.04167 | -0.08991 | 0.008772 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1953 | 701.2 | 1252 | 1122 | 1418 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 190.6 | 347.2 | -156.6 | -190.5 | -128 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 3.083 | 4.008 | -0.9248 | -1.263 | -0.6151 | 152 | 110/107/109 | 115/112/118 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.6657 | 0.6704 | -0.00463 | -0.03243 | 0.025 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 1877 | 413.4 | 1464 | 1368 | 1579 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 182.8 | 210.5 | -27.73 | -37.97 | -18.61 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 3.139 | 2.953 | 0.1856 | 0.02545 | 0.3474 | 360 | 244/239/236 | 236/242/246 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.6803 | 0.696 | -0.01562 | -0.04103 | 0.009115 | 512 | 354/346/345 | 351/354/364 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 1901 | 506.4 | 1395 | 1308 | 1488 | 512 | 354/346/345 | 351/354/364 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 185.2 | 254.7 | -69.49 | -82.86 | -57.29 | 512 | 354/346/345 | 351/354/364 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 3.121 | 3.294 | -0.173 | -0.3352 | -0.01846 | 512 | 354/346/345 | 351/354/364 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.8882 | 0.7566 | 0.1316 | 0.07237 | 0.1996 | 152 | 134/135/136 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 4202 | 701.2 | 3501 | 3005 | 4081 | 152 | 134/135/136 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 3905 | 347.2 | 3558 | 3061 | 4140 | 152 | 134/135/136 | 115/112/118 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 36.52 | 4.008 | 32.51 | 27.73 | 38.27 | 152 | 134/135/136 | 115/112/118 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.7593 | 0.6704 | 0.08889 | 0.05278 | 0.125 | 360 | 270/273/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3647 | 413.4 | 3233 | 2895 | 3638 | 360 | 270/273/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3473 | 210.5 | 3262 | 2925 | 3671 | 360 | 270/273/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 32.19 | 2.953 | 29.24 | 26.06 | 33.06 | 360 | 270/273/277 | 236/242/246 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7975 | 0.696 | 0.1016 | 0.07095 | 0.1322 | 512 | 404/408/413 | 351/354/364 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 3830 | 506.4 | 3324 | 3025 | 3634 | 512 | 404/408/413 | 351/354/364 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3616 | 254.7 | 3361 | 3059 | 3676 | 512 | 404/408/413 | 351/354/364 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 33.62 | 3.294 | 30.33 | 27.48 | 33.32 | 512 | 404/408/413 | 351/354/364 | 0 |
| C0: thinking vs few-shot | humaneval | pass@1 | thinking/C0 | few-shot/C0 | 0.8882 | 0.7149 | 0.1732 | 0.1118 | 0.2412 | 152 | 134/135/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | tokens per correct | thinking/C0 | few-shot/C0 | 4202 | 1953 | 2249 | 1758 | 2793 | 152 | 134/135/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | generated tokens per correct | thinking/C0 | few-shot/C0 | 3905 | 190.6 | 3714 | 3206 | 4296 | 152 | 134/135/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | seconds per correct | thinking/C0 | few-shot/C0 | 36.52 | 3.083 | 33.44 | 28.51 | 39.24 | 152 | 134/135/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | mbpp | pass@1 | thinking/C0 | few-shot/C0 | 0.7593 | 0.6657 | 0.09352 | 0.05924 | 0.1269 | 360 | 270/273/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | tokens per correct | thinking/C0 | few-shot/C0 | 3647 | 1877 | 1769 | 1454 | 2119 | 360 | 270/273/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | generated tokens per correct | thinking/C0 | few-shot/C0 | 3473 | 182.8 | 3290 | 2951 | 3702 | 360 | 270/273/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | mbpp | seconds per correct | thinking/C0 | few-shot/C0 | 32.19 | 3.139 | 29.05 | 25.86 | 32.86 | 360 | 270/273/277 | 244/239/236 | 0 |
| C0: thinking vs few-shot | combined | pass@1 | thinking/C0 | few-shot/C0 | 0.7975 | 0.6803 | 0.1172 | 0.08529 | 0.1491 | 512 | 404/408/413 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | tokens per correct | thinking/C0 | few-shot/C0 | 3830 | 1901 | 1929 | 1665 | 2209 | 512 | 404/408/413 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | generated tokens per correct | thinking/C0 | few-shot/C0 | 3616 | 185.2 | 3430 | 3125 | 3750 | 512 | 404/408/413 | 354/346/345 | 0 |
| C0: thinking vs few-shot | combined | seconds per correct | thinking/C0 | few-shot/C0 | 33.62 | 3.121 | 30.5 | 27.66 | 33.48 | 512 | 404/408/413 | 354/346/345 | 0 |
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
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.6908 | 0.6689 | 0.02193 | -0.03947 | 0.08114 | 152 | 105/104/106 | 105/102/98 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 3338 | 1089 | 2249 | 1991 | 2566 | 152 | 105/104/106 | 105/102/98 | 0 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 290.3 | 444.8 | -154.4 | -199.5 | -117.7 | 152 | 105/104/106 | 105/102/98 | 0 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 4.821 | 5.883 | -1.062 | -1.733 | -0.5133 | 152 | 105/104/106 | 105/102/98 | 0 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.65 | 0.637 | 0.01296 | -0.02317 | 0.05185 | 360 | 234/235/233 | 229/230/229 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 3433 | 927.8 | 2506 | 2286 | 2750 | 360 | 234/235/233 | 229/230/229 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 346.9 | 402.8 | -55.93 | -157.9 | 42.22 | 360 | 234/235/233 | 229/230/229 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 5.665 | 5.768 | -0.1036 | -1.234 | 0.9882 | 360 | 234/235/233 | 229/230/229 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.6621 | 0.6465 | 0.01562 | -0.01499 | 0.04883 | 512 | 339/339/339 | 334/332/327 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 3404 | 977.4 | 2426 | 2242 | 2620 | 512 | 339/339/339 | 334/332/327 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 329.3 | 415.8 | -86.53 | -157 | -14.44 | 512 | 339/339/339 | 334/332/327 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 5.403 | 5.804 | -0.4016 | -1.155 | 0.3903 | 512 | 339/339/339 | 334/332/327 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.8662 | 0.6689 | 0.1974 | 0.136 | 0.2632 | 152 | 131/132/132 | 105/102/98 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 6462 | 1089 | 5373 | 4692 | 6146 | 152 | 131/132/132 | 105/102/98 | 0 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 5974 | 444.8 | 5529 | 4855 | 6319 | 152 | 131/132/132 | 105/102/98 | 0 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 55.1 | 5.883 | 49.22 | 42.9 | 56.67 | 152 | 131/132/132 | 105/102/98 | 0 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.7463 | 0.637 | 0.1093 | 0.0713 | 0.1454 | 360 | 267/270/269 | 229/230/229 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 6318 | 927.8 | 5390 | 4885 | 5981 | 360 | 267/270/269 | 229/230/229 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 5882 | 402.8 | 5479 | 4969 | 6082 | 360 | 267/270/269 | 229/230/229 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 54.16 | 5.768 | 48.39 | 43.77 | 53.96 | 360 | 267/270/269 | 229/230/229 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.7819 | 0.6465 | 0.1354 | 0.1035 | 0.1667 | 512 | 398/402/401 | 334/332/327 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 6365 | 977.4 | 5388 | 4945 | 5818 | 512 | 398/402/401 | 334/332/327 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 5912 | 415.8 | 5497 | 5054 | 5929 | 512 | 398/402/401 | 334/332/327 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 54.47 | 5.804 | 48.67 | 44.55 | 52.64 | 512 | 398/402/401 | 334/332/327 | 0 |
| B: thinking vs few-shot | humaneval | pass@1 | thinking/B | few-shot/B | 0.8662 | 0.6908 | 0.1754 | 0.114 | 0.2434 | 152 | 131/132/132 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | tokens per correct | thinking/B | few-shot/B | 6462 | 3338 | 3124 | 2479 | 3853 | 152 | 131/132/132 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B | few-shot/B | 5974 | 290.3 | 5684 | 5004 | 6476 | 152 | 131/132/132 | 105/104/106 | 0 |
| B: thinking vs few-shot | humaneval | seconds per correct | thinking/B | few-shot/B | 55.1 | 4.821 | 50.28 | 43.94 | 57.91 | 152 | 131/132/132 | 105/104/106 | 0 |
| B: thinking vs few-shot | mbpp | pass@1 | thinking/B | few-shot/B | 0.7463 | 0.65 | 0.0963 | 0.05833 | 0.1361 | 360 | 267/270/269 | 234/235/233 | 0 |
| B: thinking vs few-shot | mbpp | tokens per correct | thinking/B | few-shot/B | 6318 | 3433 | 2885 | 2430 | 3388 | 360 | 267/270/269 | 234/235/233 | 0 |
| B: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B | few-shot/B | 5882 | 346.9 | 5535 | 5016 | 6141 | 360 | 267/270/269 | 234/235/233 | 0 |
| B: thinking vs few-shot | mbpp | seconds per correct | thinking/B | few-shot/B | 54.16 | 5.665 | 48.5 | 43.88 | 54.08 | 360 | 267/270/269 | 234/235/233 | 0 |
| B: thinking vs few-shot | combined | pass@1 | thinking/B | few-shot/B | 0.7819 | 0.6621 | 0.1198 | 0.08529 | 0.1543 | 512 | 398/402/401 | 339/339/339 | 0 |
| B: thinking vs few-shot | combined | tokens per correct | thinking/B | few-shot/B | 6365 | 3404 | 2962 | 2548 | 3354 | 512 | 398/402/401 | 339/339/339 | 0 |
| B: thinking vs few-shot | combined | generated tokens per correct | thinking/B | few-shot/B | 5912 | 329.3 | 5583 | 5147 | 6032 | 512 | 398/402/401 | 339/339/339 | 0 |
| B: thinking vs few-shot | combined | seconds per correct | thinking/B | few-shot/B | 54.47 | 5.403 | 49.07 | 45.11 | 53.21 | 512 | 398/402/401 | 339/339/339 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7654 | 0.8026 | -0.03728 | -0.09211 | 0.01541 | 152 | 118/117/114 | 125/120/121 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1526 | 396.2 | 1130 | 1034 | 1257 | 152 | 118/117/114 | 125/120/121 | 0 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 162.9 | 154.4 | 8.51 | -2.127 | 19.66 | 152 | 118/117/114 | 125/120/121 | 0 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.177 | 2.849 | 0.328 | 0.1263 | 0.543 | 152 | 118/117/114 | 125/120/121 | 0 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7833 | 0.7519 | 0.03148 | 0.0009259 | 0.06296 | 360 | 282/279/285 | 272/271/269 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1569 | 447.3 | 1121 | 1006 | 1273 | 360 | 282/279/285 | 272/271/269 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 239.1 | 191.4 | 47.7 | -52.06 | 179.6 | 360 | 282/279/285 | 272/271/269 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.367 | 3.719 | 0.6475 | -0.4078 | 2.014 | 360 | 282/279/285 | 272/271/269 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.778 | 0.7669 | 0.01107 | -0.01497 | 0.03776 | 512 | 400/396/399 | 397/391/390 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1556 | 431.3 | 1125 | 1031 | 1239 | 512 | 400/396/399 | 397/391/390 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 217 | 179.8 | 37.22 | -29.61 | 134.5 | 512 | 400/396/399 | 397/391/390 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.021 | 3.448 | 0.573 | -0.1196 | 1.594 | 512 | 400/396/399 | 397/391/390 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.8969 | 0.8026 | 0.0943 | 0.04386 | 0.1491 | 152 | 138/135/136 | 125/120/121 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3379 | 396.2 | 2983 | 2648 | 3361 | 152 | 138/135/136 | 125/120/121 | 0 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3168 | 154.4 | 3013 | 2679 | 3395 | 152 | 138/135/136 | 125/120/121 | 0 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 29.62 | 2.849 | 26.77 | 23.73 | 30.22 | 152 | 138/135/136 | 125/120/121 | 0 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.8481 | 0.7519 | 0.0963 | 0.06572 | 0.1287 | 360 | 302/304/310 | 272/271/269 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3213 | 447.3 | 2766 | 2513 | 3044 | 360 | 302/304/310 | 272/271/269 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 2991 | 191.4 | 2799 | 2543 | 3081 | 360 | 302/304/310 | 272/271/269 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 28.42 | 3.719 | 24.7 | 22.33 | 27.31 | 360 | 302/304/310 | 272/271/269 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.8626 | 0.7669 | 0.0957 | 0.06706 | 0.125 | 512 | 440/439/446 | 397/391/390 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3264 | 431.3 | 2833 | 2626 | 3044 | 512 | 440/439/446 | 397/391/390 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3046 | 179.8 | 2866 | 2659 | 3078 | 512 | 440/439/446 | 397/391/390 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 28.79 | 3.448 | 25.34 | 23.44 | 27.31 | 512 | 440/439/446 | 397/391/390 | 0 |
| B_oracle: thinking vs few-shot | humaneval | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.8969 | 0.7654 | 0.1316 | 0.07018 | 0.193 | 152 | 138/135/136 | 118/117/114 | 0 |
| B_oracle: thinking vs few-shot | humaneval | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3379 | 1526 | 1853 | 1540 | 2209 | 152 | 138/135/136 | 118/117/114 | 0 |
| B_oracle: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3168 | 162.9 | 3005 | 2668 | 3389 | 152 | 138/135/136 | 118/117/114 | 0 |
| B_oracle: thinking vs few-shot | humaneval | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 29.62 | 3.177 | 26.44 | 23.36 | 29.96 | 152 | 138/135/136 | 118/117/114 | 0 |
| B_oracle: thinking vs few-shot | mbpp | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.8481 | 0.7833 | 0.06481 | 0.03796 | 0.09259 | 360 | 302/304/310 | 282/279/285 | 0 |
| B_oracle: thinking vs few-shot | mbpp | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3213 | 1569 | 1644 | 1377 | 1912 | 360 | 302/304/310 | 282/279/285 | 0 |
| B_oracle: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 2991 | 239.1 | 2752 | 2474 | 3047 | 360 | 302/304/310 | 282/279/285 | 0 |
| B_oracle: thinking vs few-shot | mbpp | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 28.42 | 4.367 | 24.05 | 21.43 | 26.81 | 360 | 302/304/310 | 282/279/285 | 0 |
| B_oracle: thinking vs few-shot | combined | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.8626 | 0.778 | 0.08464 | 0.05794 | 0.1113 | 512 | 440/439/446 | 400/396/399 | 0 |
| B_oracle: thinking vs few-shot | combined | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3264 | 1556 | 1708 | 1496 | 1905 | 512 | 440/439/446 | 400/396/399 | 0 |
| B_oracle: thinking vs few-shot | combined | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3046 | 217 | 2829 | 2607 | 3041 | 512 | 440/439/446 | 400/396/399 | 0 |
| B_oracle: thinking vs few-shot | combined | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 28.79 | 4.021 | 24.77 | 22.72 | 26.74 | 512 | 440/439/446 | 400/396/399 | 0 |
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
| 2048 | baseline | C0 | 0.696 | 351/354/364 | 492.9 | 241.2 | 3.158 | 0.000651 |
| 2048 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 2048 | baseline | B | 0.6465 | 334/332/327 | 919.6 | 358 | 5.217 | 0.001302 |
| 2048 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | baseline | B_oracle | 0.7669 | 397/391/390 | 395 | 143.5 | 3.078 | 0.001953 |
| 2048 | few-shot | C0 | 0.6803 | 354/346/345 | 1887 | 171.7 | 2.982 | 0.000651 |
| 2048 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 2048 | few-shot | B | 0.6621 | 339/339/339 | 3347 | 272.9 | 4.82 | 0.001302 |
| 2048 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | few-shot | B_oracle | 0.778 | 400/396/399 | 1484 | 145.1 | 3.278 | 0.003906 |
| 2048 | thinking | C0 | 0.4342 | 228/212/227 | 4228 | 3833 | 34.83 | 0.5091 |
| 2048 | thinking | A | 0.151 | 70/79/83 | 1.07e+04 | 9589 | 88.42 | 0.3385 |
| 2048 | thinking | B | 0.3717 | 178/193/200 | 7278 | 6521 | 59.04 | 0.3429 |
| 2048 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 2048 | thinking | B_oracle | 0.4466 | 225/234/227 | 4107 | 3684 | 34.51 | 0.5182 |
| 4096 | baseline | C0 | 0.696 | 351/354/364 | 494.8 | 243.2 | 3.177 | 0.000651 |
| 4096 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 4096 | baseline | B | 0.6465 | 334/332/327 | 927.9 | 366.3 | 5.301 | 0.001302 |
| 4096 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | baseline | B_oracle | 0.7669 | 397/391/390 | 400.2 | 148.7 | 3.131 | 0.001953 |
| 4096 | few-shot | C0 | 0.6803 | 354/346/345 | 1889 | 173.7 | 3.002 | 0.000651 |
| 4096 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 4096 | few-shot | B | 0.6621 | 339/339/339 | 3355 | 281 | 4.903 | 0.001302 |
| 4096 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | few-shot | B_oracle | 0.778 | 400/396/399 | 1495 | 155.4 | 3.384 | 0.003906 |
| 4096 | thinking | C0 | 0.6745 | 340/344/352 | 3714 | 3461 | 31.76 | 0.2038 |
| 4096 | thinking | A | 0.1875 | 96/98/94 | 1.083e+04 | 9945 | 92.4 | 0.1172 |
| 4096 | thinking | B | 0.6549 | 342/337/327 | 6147 | 5647 | 51.56 | 0.1148 |
| 4096 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 4096 | thinking | B_oracle | 0.7253 | 373/372/369 | 3476 | 3215 | 30.23 | 0.1816 |
| 8192 | baseline | C0 | 0.696 | 351/354/364 | 498.6 | 247 | 3.216 | 0.000651 |
| 8192 | baseline | A | 0.1764 | 91/86/94 | 1645 | 677.4 | 11.13 | 0 |
| 8192 | baseline | B | 0.6465 | 334/332/327 | 944.4 | 382.8 | 5.469 | 0.001302 |
| 8192 | baseline | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | baseline | B_oracle | 0.7669 | 397/391/390 | 410.5 | 159 | 3.236 | 0.001953 |
| 8192 | few-shot | C0 | 0.6803 | 354/346/345 | 1893 | 177.5 | 3.042 | 0.000651 |
| 8192 | few-shot | A | 0.1868 | 94/95/98 | 5722 | 381.4 | 9.64 | 0 |
| 8192 | few-shot | B | 0.6621 | 339/339/339 | 3372 | 297.1 | 5.07 | 0.001302 |
| 8192 | few-shot | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | few-shot | B_oracle | 0.778 | 400/396/399 | 1515 | 175.9 | 3.596 | 0.003906 |
| 8192 | thinking | C0 | 0.7793 | 394/398/405 | 3741 | 3521 | 32.59 | 0.03906 |
| 8192 | thinking | A | 0.1966 | 100/100/102 | 1.152e+04 | 1.068e+04 | 99.79 | 0.02604 |
| 8192 | thinking | B | 0.765 | 390/394/391 | 6218 | 5762 | 52.92 | 0.02045 |
| 8192 | thinking | A_oracle | 0.2461 | 126/126/126 | 0 | 0 | 3.7 | 0 |
| 8192 | thinking | B_oracle | 0.8535 | 437/435/439 | 3260 | 3039 | 28.7 | 0.01432 |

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
| BO | thinking | 41 | 4749 | 3960 | 0.8171 | 0.7317 |

### Region categories and inline Python

A quotation only copies the prompt and is not a draft. An edited copy is mostly copied with some lines changed, and a new draft copies nothing; both are drafts. Inline counts are exploratory and never make a trace a draft: a fragment in the prompt is referenced, clear Python elsewhere is new, and a fragment valid in both languages is ambiguous.

| kind | config | traces | quotation_regions | edited_copy_regions | new_draft_regions | edited_copy_tokens | new_draft_tokens | inline_referenced | inline_new | inline_ambiguous | traces_with_inline_new |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 | thinking | 1536 | 0 | 0 | 27 | 0 | 815 | 1487 | 116 | 21639 | 50 |
| B | thinking | 1529 | 143 | 21 | 14 | 933 | 343 | 11739 | 2897 | 9139 | 262 |
| BO | thinking | 1536 | 363 | 43 | 27 | 1713 | 622 | 14855 | 2171 | 10663 | 356 |
