# Analysis summary

Run directories: runs/main/run-1, runs/main/run-2, runs/main/run-3. Runs: 1, 2, 3. 512 tasks, 23040 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Tokens of a correct attempt is the mean over a run's solved attempts alone, failures left out. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens of a correct attempt (total) | tokens of a correct attempt (total), per run | tokens of a correct attempt (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 152 | 113/110/115 | 0.7412 | 0.7434; 0.7237; 0.7566 | 0.7237 to 0.7566 | 715.6 | 711.9; 735.3; 699.7 | 699.7 to 735.3 | 502.4 | 500.7; 501.3; 505.1 | 500.7 to 505.1 | 354.4 | 351.8; 365.5; 345.9 | 345.9 to 365.5 | 4.079 | 4.052; 4.196; 3.987 | 3.987 to 4.196 | 2.424 | 2.415; 2.443; 2.415 | 2.415 to 2.443 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | C0 | mbpp | 360 | 236/243/248 | 0.6731 | 0.6556; 0.675; 0.6889 | 0.6556 to 0.6889 | 411.7 | 399.9; 454.9; 380.4 | 380.4 to 454.9 | 246.7 | 247.3; 246.6; 246.2 | 246.2 to 247.3 | 209.7 | 192.5; 253.4; 183.1 | 183.1 to 253.4 | 2.929 | 2.762; 3.379; 2.647 | 2.647 to 3.379 | 1.375 | 1.224; 1.677; 1.225 | 1.224 to 1.677 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| baseline | C0 | combined | 512 | 349/353/363 | 0.6934 | 0.6816; 0.6895; 0.709 | 0.6816 to 0.709 | 508.3 | 500.9; 542.3; 481.6 | 481.6 to 542.3 | 327.8 | 329.3; 326; 328.2 | 326 to 329.3 | 255.7 | 244.1; 288.3; 234.6 | 234.6 to 288.3 | 3.295 | 3.179; 3.634; 3.071 | 3.071 to 3.634 | 1.687 | 1.577; 1.904; 1.578 | 1.577 to 1.904 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |
| baseline | A | humaneval | 152 | 14/13/13 | 0.08772 | 0.09211; 0.08553; 0.08553 | 0.08553 to 0.09211 | 4649 | 4447; 4757; 4743 | 4447 to 4757 | 364.6 | 377.3; 369.2; 347.4 | 347.4 to 377.3 | 1963 | 1891; 2005; 1991 | 1891 to 2005 | 26.85 | 25.73; 27.43; 27.4 | 25.73 to 27.43 | 2.984 | 2.999; 2.977; 2.977 | 2.977 to 2.999 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | mbpp | 360 | 55/51/58 | 0.1519 | 0.1528; 0.1417; 0.1611 | 0.1417 to 0.1611 | 1586 | 1572; 1692; 1494 | 1494 to 1692 | 220.4 | 221.4; 218.7; 221.2 | 218.7 to 221.4 | 641.3 | 635.6; 682.4; 605.9 | 605.9 to 682.4 | 11.28 | 11.16; 12.03; 10.65 | 10.65 to 12.03 | 2.33 | 2.321; 2.334; 2.335 | 2.321 to 2.335 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A | combined | 512 | 69/64/71 | 0.1328 | 0.1348; 0.125; 0.1387 | 0.125 to 0.1387 | 2186 | 2155; 2315; 2089 | 2089 to 2315 | 248.9 | 253; 249.3; 244.3 | 244.3 to 253 | 900.3 | 890.4; 951; 859.6 | 859.6 to 951 | 14.33 | 14.12; 15.16; 13.72 | 13.72 to 15.16 | 2.524 | 2.522; 2.525; 2.526 | 2.522 to 2.526 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | humaneval | 152 | 66/64/61 | 0.4189 | 0.4342; 0.4211; 0.4013 | 0.4013 to 0.4342 | 1740 | 1689; 1729; 1802 | 1689 to 1802 | 750 | 747.4; 750.8; 751.9 | 747.4 to 751.9 | 710.4 | 696.3; 704.6; 730.3 | 696.3 to 730.3 | 9.113 | 8.784; 9.013; 9.541 | 8.784 to 9.541 | 3.625 | 3.661; 3.618; 3.594 | 3.594 to 3.661 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B | mbpp | 360 | 121/118/125 | 0.337 | 0.3361; 0.3278; 0.3472 | 0.3278 to 0.3472 | 1757 | 1585; 2028; 1659 | 1585 to 2028 | 499.6 | 503.7; 493.2; 501.9 | 493.2 to 503.7 | 764.4 | 589.4; 1009; 695.4 | 589.4 to 1009 | 10.54 | 8.769; 13.04; 9.804 | 8.769 to 13.04 | 3.345 | 2.736; 4.104; 3.194 | 2.736 to 4.104 | 0.001852 | 0; 0.004167; 0.001389 | 0 to 0.004167 |
| baseline | B | combined | 512 | 187/182/186 | 0.3613 | 0.3652; 0.3555; 0.3633 | 0.3555 to 0.3652 | 1750 | 1622; 1923; 1706 | 1622 to 1923 | 585.8 | 589.7; 583.8; 583.9 | 583.8 to 589.7 | 745.2 | 627.1; 901.7; 706.9 | 627.1 to 901.7 | 10.04 | 8.774; 11.62; 9.717 | 8.774 to 11.62 | 3.428 | 3.01; 3.96; 3.313 | 3.01 to 3.96 | 0.001302 | 0; 0.00293; 0.0009766 | 0 to 0.00293 |
| baseline | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 152 | 70/64/67 | 0.4408 | 0.4605; 0.4211; 0.4408 | 0.4211 to 0.4605 | 722.1 | 691; 755.5; 719.9 | 691 to 755.5 | 322.2 | 322.2; 320.9; 323.5 | 320.9 to 323.5 | 281.4 | 269.7; 294.7; 279.7 | 269.7 to 294.7 | 4.828 | 4.628; 5.053; 4.802 | 4.628 to 5.053 | 2.023 | 2.019; 2.04; 2.011 | 2.011 to 2.04 | 0 | 0; 0; 0 | 0 to 0 |
| baseline | B_oracle | mbpp | 360 | 179/179/174 | 0.4926 | 0.4972; 0.4972; 0.4833 | 0.4833 to 0.4972 | 682.3 | 767.3; 674.6; 605 | 605 to 767.3 | 274.7 | 274.1; 274.3; 275.6 | 274.1 to 275.6 | 291.6 | 380.3; 287.7; 206.9 | 206.9 to 380.3 | 5.419 | 6.307; 5.354; 4.595 | 4.595 to 6.307 | 2.282 | 2.74; 2.274; 1.833 | 1.833 to 2.74 | 0.002778 | 0.005556; 0.002778; 0 | 0 to 0.005556 |
| baseline | B_oracle | combined | 512 | 249/243/241 | 0.4772 | 0.4863; 0.4746; 0.4707 | 0.4707 to 0.4863 | 692.9 | 745.8; 695.9; 636.9 | 636.9 to 745.8 | 287.7 | 287.6; 286.6; 288.9 | 286.6 to 288.9 | 288.6 | 349.2; 289.5; 227.1 | 227.1 to 349.2 | 5.254 | 5.835; 5.275; 4.653 | 4.653 to 5.835 | 2.205 | 2.526; 2.204; 1.885 | 1.885 to 2.526 | 0.001953 | 0.003906; 0.001953; 0 | 0 to 0.003906 |
| few-shot | C0 | humaneval | 152 | 110/107/109 | 0.7149 | 0.7237; 0.7039; 0.7171 | 0.7039 to 0.7237 | 1953 | 1923; 1986; 1949 | 1923 to 1986 | 1376 | 1377; 1376; 1374 | 1374 to 1377 | 190.6 | 182.5; 196.6; 192.7 | 182.5 to 196.6 | 3.075 | 2.987; 3.146; 3.093 | 2.987 to 3.146 | 1.61 | 1.589; 1.613; 1.629 | 1.589 to 1.629 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | C0 | mbpp | 360 | 246/240/237 | 0.6694 | 0.6833; 0.6667; 0.6583 | 0.6583 to 0.6833 | 1867 | 1873; 1852; 1876 | 1852 to 1876 | 1218 | 1219; 1218; 1218 | 1218 to 1219 | 181.7 | 222.3; 159.9; 162.9 | 159.9 to 222.3 | 3.108 | 3.518; 2.876; 2.93 | 2.876 to 3.518 | 1.472 | 1.78; 1.314; 1.323 | 1.314 to 1.78 | 0.0009259 | 0.002778; 0; 0 | 0 to 0.002778 |
| few-shot | C0 | combined | 512 | 356/347/346 | 0.6829 | 0.6953; 0.6777; 0.6758 | 0.6758 to 0.6953 | 1894 | 1888; 1893; 1899 | 1888 to 1899 | 1267 | 1268; 1267; 1267 | 1267 to 1268 | 184.5 | 210; 171.2; 172.3 | 171.2 to 210 | 3.098 | 3.354; 2.959; 2.981 | 2.959 to 3.354 | 1.513 | 1.723; 1.403; 1.414 | 1.403 to 1.723 | 0.000651 | 0.001953; 0; 0 | 0 to 0.001953 |
| few-shot | A | humaneval | 152 | 19/19/20 | 0.1272 | 0.125; 0.125; 0.1316 | 0.125 to 0.1316 | 8970 | 9124; 9121; 8665 | 8665 to 9124 | 1092 | 1093; 1092; 1092 | 1092 to 1093 | 612.8 | 625.2; 621.8; 591.4 | 591.4 to 625.2 | 14.02 | 14.28; 14.2; 13.57 | 13.57 to 14.28 | 2.402 | 2.407; 2.4; 2.4 | 2.4 to 2.407 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | mbpp | 360 | 53/56/57 | 0.1537 | 0.1472; 0.1556; 0.1583 | 0.1472 to 0.1583 | 6763 | 7055; 6680; 6555 | 6555 to 7055 | 1025 | 1024; 1024; 1025 | 1024 to 1025 | 445.7 | 465.3; 443.8; 427.9 | 427.9 to 465.3 | 11.22 | 12.06; 10.92; 10.69 | 10.69 to 12.06 | 2.329 | 2.379; 2.307; 2.299 | 2.299 to 2.379 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A | combined | 512 | 72/75/77 | 0.1458 | 0.1406; 0.1465; 0.1504 | 0.1406 to 0.1504 | 7334 | 7601; 7298; 7103 | 7103 to 7601 | 1042 | 1042; 1042; 1042 | 1042 to 1042 | 488.9 | 507.5; 488.9; 470.4 | 470.4 to 507.5 | 11.95 | 12.64; 11.75; 11.44 | 11.44 to 12.64 | 2.35 | 2.387; 2.335; 2.329 | 2.329 to 2.387 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | humaneval | 152 | 100/98/102 | 0.6579 | 0.6579; 0.6447; 0.6711 | 0.6447 to 0.6711 | 3506 | 3505; 3580; 3434 | 3434 to 3580 | 2283 | 2286; 2280; 2284 | 2280 to 2286 | 304.9 | 303.9; 314.7; 296.3 | 296.3 to 314.7 | 5.026 | 5.024; 5.145; 4.909 | 4.909 to 5.145 | 3.292 | 3.285; 3.31; 3.28 | 3.28 to 3.31 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B | mbpp | 360 | 220/222/223 | 0.6157 | 0.6111; 0.6167; 0.6194 | 0.6111 to 0.6194 | 3624 | 3628; 3598; 3647 | 3598 to 3647 | 2148 | 2151; 2147; 2145 | 2145 to 2151 | 365.9 | 345.1; 343.5; 409.2 | 343.5 to 409.2 | 5.939 | 5.832; 5.654; 6.332 | 5.654 to 6.332 | 3.609 | 3.51; 3.442; 3.876 | 3.442 to 3.876 | 0.001852 | 0.001389; 0.001389; 0.002778 | 0.001389 to 0.002778 |
| few-shot | B | combined | 512 | 320/320/325 | 0.6283 | 0.625; 0.625; 0.6348 | 0.625 to 0.6348 | 3587 | 3590; 3592; 3580 | 3580 to 3592 | 2190 | 2193; 2188; 2189 | 2188 to 2193 | 346.9 | 332.2; 334.7; 373.8 | 332.2 to 373.8 | 5.654 | 5.58; 5.498; 5.886 | 5.498 to 5.886 | 3.515 | 3.443; 3.403; 3.699 | 3.403 to 3.699 | 0.001302 | 0.0009766; 0.0009766; 0.001953 | 0.0009766 to 0.001953 |
| few-shot | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 152 | 113/113/111 | 0.739 | 0.7434; 0.7434; 0.7303 | 0.7303 to 0.7434 | 1580 | 1570; 1572; 1598 | 1570 to 1598 | 1154 | 1156; 1157; 1150 | 1150 to 1157 | 168.6 | 167; 169.5; 169.4 | 167 to 169.5 | 3.263 | 3.221; 3.245; 3.323 | 3.221 to 3.323 | 2.254 | 2.241; 2.273; 2.247 | 2.241 to 2.273 | 0 | 0; 0; 0 | 0 to 0 |
| few-shot | B_oracle | mbpp | 360 | 297/296/295 | 0.8222 | 0.825; 0.8222; 0.8194 | 0.8194 to 0.825 | 1495 | 1490; 1439; 1555 | 1439 to 1555 | 1129 | 1128; 1130; 1129 | 1128 to 1130 | 228.2 | 228; 172.5; 284.1 | 172.5 to 284.1 | 4.125 | 4.112; 3.558; 4.706 | 3.558 to 4.706 | 2.954 | 2.958; 2.486; 3.417 | 2.486 to 3.417 | 0.005556 | 0.005556; 0.002778; 0.008333 | 0.002778 to 0.008333 |
| few-shot | B_oracle | combined | 512 | 410/409/406 | 0.7975 | 0.8008; 0.7988; 0.793 | 0.793 to 0.8008 | 1518 | 1512; 1476; 1567 | 1476 to 1567 | 1136 | 1135; 1137; 1135 | 1135 to 1137 | 211.9 | 211.2; 171.6; 252.8 | 171.6 to 252.8 | 3.889 | 3.866; 3.471; 4.328 | 3.471 to 4.328 | 2.746 | 2.745; 2.423; 3.07 | 2.423 to 3.07 | 0.003906 | 0.003906; 0.001953; 0.005859 | 0.001953 to 0.005859 |
| thinking | C0 | humaneval | 152 | 133/129/136 | 0.8728 | 0.875; 0.8487; 0.8947 | 0.8487 to 0.8947 | 4280 | 4257; 4574; 4010 | 4010 to 4574 | 3332 | 3286; 3546; 3163 | 3163 to 3546 | 3978 | 3956; 4263; 3715 | 3715 to 4263 | 37.19 | 37.04; 39.85; 34.68 | 34.68 to 39.85 | 31.78 | 31.78; 33.23; 30.33 | 30.33 to 33.23 | 0.01316 | 0.01316; 0.01974; 0.006579 | 0.006579 to 0.01974 |
| thinking | C0 | mbpp | 360 | 270/274/279 | 0.762 | 0.75; 0.7611; 0.775 | 0.75 to 0.775 | 3634 | 3701; 3690; 3509 | 3509 to 3701 | 2376 | 2350; 2386; 2392 | 2350 to 2392 | 3460 | 3525; 3517; 3339 | 3339 to 3525 | 32.07 | 32.7; 32.59; 30.9 | 30.9 to 32.7 | 23.82 | 23.92; 24.21; 23.34 | 23.34 to 24.21 | 0.006481 | 0.008333; 0.008333; 0.002778 | 0.002778 to 0.008333 |
| thinking | C0 | combined | 512 | 403/403/415 | 0.7949 | 0.7871; 0.7871; 0.8105 | 0.7871 to 0.8105 | 3844 | 3885; 3973; 3673 | 3673 to 3973 | 2687 | 2659; 2757; 2644 | 2644 to 2757 | 3628 | 3667; 3756; 3462 | 3462 to 3756 | 33.73 | 34.13; 34.92; 32.14 | 32.14 to 34.92 | 26.18 | 26.25; 26.88; 25.41 | 25.41 to 26.88 | 0.008464 | 0.009766; 0.01172; 0.003906 | 0.003906 to 0.01172 |
| thinking | A | humaneval | 152 | 19/16/16 | 0.1118 | 0.125; 0.1053; 0.1053 | 0.1053 to 0.125 | 2.536e+04 | 2.158e+04; 2.627e+04; 2.821e+04 | 2.158e+04 to 2.821e+04 | 2365 | 2614; 1927; 2553 | 1927 to 2614 | 2.327e+04 | 1.973e+04; 2.408e+04; 2.602e+04 | 1.973e+04 to 2.602e+04 | 217.8 | 184.4; 224.9; 244.3 | 184.4 to 244.3 | 24.77 | 23.66; 24.31; 26.36 | 23.66 to 26.36 | 0.01096 | 0.006579; 0.006579; 0.01974 | 0.006579 to 0.01974 |
| thinking | A | mbpp | 360 | 55/56/61 | 0.1593 | 0.1528; 0.1556; 0.1694 | 0.1528 to 0.1694 | 1.363e+04 | 1.48e+04; 1.367e+04; 1.243e+04 | 1.243e+04 to 1.48e+04 | 1912 | 2052; 1779; 1904 | 1779 to 2052 | 1.276e+04 | 1.389e+04; 1.277e+04; 1.161e+04 | 1.161e+04 to 1.389e+04 | 119.4 | 130.8; 119.1; 108.4 | 108.4 to 130.8 | 19.58 | 20.6; 19.15; 18.99 | 18.99 to 20.6 | 0.001852 | 0.002778; 0.002778; 0 | 0 to 0.002778 |
| thinking | A | combined | 512 | 74/72/77 | 0.1452 | 0.1445; 0.1406; 0.1504 | 0.1406 to 0.1504 | 1.624e+04 | 1.654e+04; 1.647e+04; 1.571e+04 | 1.571e+04 to 1.654e+04 | 2016 | 2196; 1812; 2039 | 1812 to 2196 | 1.509e+04 | 1.539e+04; 1.528e+04; 1.46e+04 | 1.46e+04 to 1.539e+04 | 141.2 | 144.5; 142.6; 136.6 | 136.6 to 144.5 | 21.12 | 21.51; 20.68; 21.17 | 20.68 to 21.51 | 0.004557 | 0.003906; 0.003906; 0.005859 | 0.003906 to 0.005859 |
| thinking | B | humaneval | 152 | 114/113/110 | 0.739 | 0.75; 0.7434; 0.7237 | 0.7237 to 0.75 | 7582 | 7008; 7610; 8128 | 7008 to 8128 | 5199 | 4810; 5271; 5516 | 4810 to 5516 | 7010 | 6444; 7040; 7546 | 6444 to 7546 | 64.6 | 59.08; 64.79; 69.93 | 59.08 to 69.93 | 47.67 | 44.28; 48.13; 50.61 | 44.28 to 50.61 | 0.007737 | 0.0033; 0.0033; 0.01661 | 0.0033 to 0.01661 |
| thinking | B | mbpp | 360 | 208/208/216 | 0.5852 | 0.5778; 0.5778; 0.6 | 0.5778 to 0.6 | 8061 | 8327; 8103; 7752 | 7752 to 8327 | 4563 | 4638; 4561; 4489 | 4489 to 4638 | 7505 | 7765; 7539; 7210 | 7210 to 7765 | 68.98 | 71.65; 69.14; 66.16 | 66.16 to 71.65 | 40.26 | 41.3; 39.86; 39.61 | 39.61 to 41.3 | 0.001391 | 0.002782; 0.001391; 0 | 0 to 0.002782 |
| thinking | B | combined | 512 | 322/321/326 | 0.6309 | 0.6289; 0.627; 0.6367 | 0.627 to 0.6367 | 7890 | 7860; 7930; 7879 | 7860 to 7930 | 4782 | 4699; 4811; 4836 | 4699 to 4836 | 7328 | 7297; 7363; 7324 | 7297 to 7363 | 67.41 | 67.2; 67.61; 67.43 | 67.2 to 67.61 | 42.46 | 42.19; 42.31; 42.88 | 42.19 to 42.88 | 0.003263 | 0.002935; 0.001957; 0.004897 | 0.001957 to 0.004897 |
| thinking | A_oracle | humaneval | 152 | 18/18/18 | 0.1184 | 0.1184; 0.1184; 0.1184 | 0.1184 to 0.1184 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 7.06 | 7.043; 7.059; 7.079 | 7.043 to 7.079 | 1.345 | 1.346; 1.346; 1.342 | 1.342 to 1.346 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | mbpp | 360 | 82/82/82 | 0.2278 | 0.2278; 0.2278; 0.2278 | 0.2278 to 0.2278 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 3.763 | 3.784; 3.752; 3.754 | 3.752 to 3.784 | 1.349 | 1.351; 1.347; 1.35 | 1.347 to 1.351 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | A_oracle | combined | 512 | 100/100/100 | 0.1953 | 0.1953; 0.1953; 0.1953 | 0.1953 to 0.1953 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 0 | 0; 0; 0 | 0 to 0 | 4.357 | 4.371; 4.347; 4.352 | 4.347 to 4.371 | 1.348 | 1.35; 1.346; 1.347 | 1.346 to 1.35 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 152 | 117/109/113 | 0.7434 | 0.7697; 0.7171; 0.7434 | 0.7171 to 0.7697 | 4080 | 3912; 4227; 4102 | 3912 to 4227 | 3112 | 3088; 3021; 3226 | 3021 to 3226 | 3825 | 3665; 3962; 3847 | 3665 to 3962 | 35.7 | 34.17; 36.95; 35.99 | 34.17 to 36.95 | 26.3 | 26.11; 26.28; 26.5 | 26.11 to 26.5 | 0 | 0; 0; 0 | 0 to 0 |
| thinking | B_oracle | mbpp | 360 | 241/247/265 | 0.6972 | 0.6694; 0.6861; 0.7361 | 0.6694 to 0.7361 | 3911 | 3895; 3993; 3845 | 3845 to 3993 | 2721 | 2606; 2665; 2893 | 2606 to 2893 | 3640 | 3613; 3718; 3589 | 3589 to 3718 | 34.48 | 34.21; 35.28; 33.96 | 33.96 to 35.28 | 23.62 | 22.5; 23.8; 24.57 | 22.5 to 24.57 | 0.0009259 | 0; 0.002778; 0 | 0 to 0.002778 |
| thinking | B_oracle | combined | 512 | 358/356/378 | 0.7109 | 0.6992; 0.6953; 0.7383 | 0.6953 to 0.7383 | 3962 | 3901; 4065; 3922 | 3901 to 4065 | 2844 | 2764; 2774; 2993 | 2764 to 2993 | 3696 | 3630; 3793; 3666 | 3630 to 3793 | 34.85 | 34.19; 35.79; 34.57 | 34.19 to 35.79 | 24.41 | 23.57; 24.53; 25.14 | 23.57 to 25.14 | 0.000651 | 0; 0.001953; 0 | 0 to 0.001953 |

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
| baseline | C0 | 73.1 | 2329 | 0 | 0 | 1105 | 71.83 | 0.04759 | 1.516 | 0 | 0 | 0.7194 | 0.04677 |
| baseline | A | 71.81 | 1543 | 596.8 | 178.7 | 527.6 | 22.31 | 0.04675 | 1.005 | 0.3886 | 0.1164 | 0.3435 | 0.01452 |
| baseline | B | 147.8 | 3590 | 596.8 | 0 | 1229 | 35.87 | 0.09624 | 2.337 | 0.3886 | 0 | 0.8002 | 0.02335 |
| baseline | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
| baseline | B_oracle | 76.57 | 1873 | 601.9 | 0 | 1305 | 35.3 | 0.04985 | 1.219 | 0.3918 | 0 | 0.8495 | 0.02298 |
| few-shot | C0 | 411.9 | 1706 | 0 | 0 | 1134 | 84.31 | 0.2682 | 1.111 | 0 | 0 | 0.7383 | 0.05489 |
| few-shot | A | 351.5 | 940.1 | 630.3 | 178.7 | 572.1 | 74.87 | 0.2288 | 0.6121 | 0.4103 | 0.1164 | 0.3725 | 0.04874 |
| few-shot | B | 715.2 | 2998 | 630.3 | 0 | 1115 | 69.48 | 0.4656 | 1.952 | 0.4103 | 0 | 0.7257 | 0.04523 |
| few-shot | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
| few-shot | B_oracle | 365.4 | 2408 | 601.9 | 0 | 1387 | 39.35 | 0.2379 | 1.568 | 0.3918 | 0 | 0.9027 | 0.02562 |
| thinking | C0 | 71.51 | 3.994e+04 | 0 | 0 | 1150 | 51.59 | 0.04655 | 26 | 0 | 0 | 0.7487 | 0.03358 |
| thinking | A | 70.57 | 3.008e+04 | 623.3 | 177.9 | 532.4 | 69.99 | 0.04594 | 19.58 | 0.4058 | 0.1158 | 0.3466 | 0.04556 |
| thinking | B | 145.7 | 6.331e+04 | 623.3 | 0 | 1241 | 48.27 | 0.09488 | 41.22 | 0.4058 | 0 | 0.8079 | 0.03143 |
| thinking | A_oracle | 0 | 0 | 601.9 | 178.8 | 526.3 | 8.289 | 0 | 0 | 0.3918 | 0.1164 | 0.3427 | 0.005396 |
| thinking | B_oracle | 75.31 | 3.597e+04 | 601.9 | 0 | 1400 | 27.22 | 0.04903 | 23.42 | 0.3918 | 0 | 0.9114 | 0.01772 |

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
| mbpp_461_upper_ctr | mbpp | 45 | compile_error, failed_test, transpiler_rejection | no |
| mbpp_462_combinations_list | mbpp | 45 | compile_error, transpiler_rejection, truncation | stub does not compile |
| mbpp_563_extract_values | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_568_empty_list | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_579_find_dissimilar | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
| mbpp_585_expensive_items | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_65_recursive_list_sum | mbpp | 45 | compile_error, transpiler_rejection | stub does not compile |
| mbpp_67_bell_number | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection, truncation | no |
| mbpp_724_power_base_sum | mbpp | 45 | compile_error, failed_test, sanitizer_error, transpiler_rejection | no |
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
| baseline | A | True | True | 204 | 50759 |
| baseline | A | True | False | 990 | 293679 |
| baseline | A | False | False | 342 | 100751 |
| baseline | B | True | True | 548 | 321256 |
| baseline | B | True | False | 646 | 387198 |
| baseline | B | False | True | 7 | 3874 |
| baseline | B | False | False | 335 | 258163 |
| few-shot | A | True | True | 224 | 233433 |
| few-shot | A | True | False | 918 | 980200 |
| few-shot | A | False | False | 394 | 427926 |
| few-shot | B | True | True | 948 | 2074906 |
| few-shot | B | True | False | 194 | 464352 |
| few-shot | B | False | True | 17 | 38158 |
| few-shot | B | False | False | 377 | 884268 |
| thinking | A | True | True | 223 | 450006 |
| thinking | A | True | False | 1095 | 2335459 |
| thinking | A | False | False | 218 | 834000 |
| thinking | B | True | True | 965 | 4609114 |
| thinking | B | True | False | 353 | 1585456 |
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
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | 0.6731 | 0.7556 | -0.08241 | -0.1259 | -0.04074 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | 411.7 | 317.9 | 93.81 | 51.85 | 156.9 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | 209.7 | 128.6 | 81.11 | 48.85 | 137.4 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | 1.86 | 1.132 | 0.7275 | 0.414 | 1.287 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | 277.1 | 240.2 | 36.88 | 17.58 | 69.51 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | 141.1 | 97.13 | 43.99 | 25.77 | 76.08 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | 1.252 | 0.8554 | 0.3964 | 0.2163 | 0.7186 | 360 | 236/243/248 | 273/270/273 | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 0.6934 | 0.7773 | -0.08398 | -0.1191 | -0.04881 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 508.3 | 372.9 | 135.4 | 98.83 | 184.8 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 255.7 | 153.5 | 102.1 | 75 | 142.9 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 2.257 | 1.353 | 0.9043 | 0.6456 | 1.307 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 352.2 | 289.8 | 62.41 | 44.87 | 88.86 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 177.2 | 119.4 | 57.82 | 41.76 | 82.23 | 512 | 349/353/363 | 400/396/398 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.564 | 1.052 | 0.5124 | 0.3578 | 0.7565 | 512 | 349/353/363 | 400/396/398 | 0 |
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
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 0.8728 | 0.9452 | -0.07237 | -0.114 | -0.03509 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 4280 | 2974 | 1306 | 940.3 | 1727 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 3978 | 2730 | 1248 | 893 | 1658 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 36.31 | 24.66 | 11.65 | 8.199 | 15.57 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 3731 | 2811 | 920.3 | 665.2 | 1191 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 3468 | 2580 | 888 | 634.9 | 1156 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 31.65 | 23.3 | 8.346 | 5.803 | 11.03 | 152 | 133/129/136 | 143/145/143 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | 0.762 | 0.8213 | -0.05926 | -0.08519 | -0.03516 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | 3634 | 2636 | 998 | 737.2 | 1272 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | 3460 | 2466 | 994.2 | 739.9 | 1261 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | 31.09 | 22.01 | 9.086 | 6.719 | 11.6 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | 2768 | 2164 | 603.7 | 464.1 | 740.6 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | 2636 | 2025 | 610.8 | 472.2 | 746.6 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | 23.69 | 18.07 | 5.613 | 4.259 | 6.952 | 360 | 270/274/279 | 295/298/294 | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 0.7949 | 0.8581 | -0.06315 | -0.08594 | -0.04232 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 3844 | 2746 | 1097 | 882.1 | 1334 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 3628 | 2552 | 1076 | 865.5 | 1308 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 32.79 | 22.88 | 9.912 | 7.924 | 12.13 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 3054 | 2356 | 697.7 | 569.6 | 827.9 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2883 | 2190 | 693.1 | 565.9 | 822.2 | 512 | 403/403/415 | 438/443/437 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 26.05 | 19.63 | 6.425 | 5.179 | 7.701 | 512 | 403/403/415 | 438/443/437 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; B against A; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0.08772 | 0.7412 | -0.6535 | -0.7215 | -0.5789 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | 4649 | 715.6 | 3933 | 2303 | 8050 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | 1963 | 354.4 | 1608 | 913.5 | 3360 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | 26.85 | 4.079 | 22.78 | 13.42 | 46.11 | 152 | 14/13/13 | 113/110/115 | 0 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | 0.1519 | 0.6731 | -0.5213 | -0.5731 | -0.4685 | 360 | 55/51/58 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | 1586 | 411.7 | 1174 | 849.7 | 1629 | 360 | 55/51/58 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | 641.3 | 209.7 | 431.6 | 291.9 | 618 | 360 | 55/51/58 | 236/243/248 | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | 11.28 | 2.929 | 8.353 | 6.061 | 11.49 | 360 | 55/51/58 | 236/243/248 | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0.1328 | 0.6934 | -0.5605 | -0.6048 | -0.5189 | 512 | 69/64/71 | 349/353/363 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | 2186 | 508.3 | 1678 | 1288 | 2273 | 512 | 69/64/71 | 349/353/363 | 0 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | 900.3 | 255.7 | 644.6 | 476.3 | 898.5 | 512 | 69/64/71 | 349/353/363 | 0 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | 14.33 | 3.295 | 11.04 | 8.565 | 14.86 | 512 | 69/64/71 | 349/353/363 | 0 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0.4189 | 0.7412 | -0.3224 | -0.4079 | -0.2346 | 152 | 66/64/61 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | 1740 | 715.6 | 1025 | 776.9 | 1387 | 152 | 66/64/61 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | 710.4 | 354.4 | 356 | 252.4 | 507.6 | 152 | 66/64/61 | 113/110/115 | 0 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | 9.113 | 4.079 | 5.034 | 3.713 | 6.975 | 152 | 66/64/61 | 113/110/115 | 0 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | 0.337 | 0.6731 | -0.3361 | -0.3926 | -0.2806 | 360 | 121/118/125 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | 1757 | 411.7 | 1345 | 1064 | 1705 | 360 | 121/118/125 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | 764.4 | 209.7 | 554.8 | 366.3 | 811.4 | 360 | 121/118/125 | 236/243/248 | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | 10.54 | 2.929 | 7.608 | 5.432 | 10.44 | 360 | 121/118/125 | 236/243/248 | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0.3613 | 0.6934 | -0.332 | -0.377 | -0.2884 | 512 | 187/182/186 | 349/353/363 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | 1750 | 508.3 | 1242 | 1050 | 1492 | 512 | 187/182/186 | 349/353/363 | 0 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | 745.2 | 255.7 | 489.5 | 364 | 653.8 | 512 | 187/182/186 | 349/353/363 | 0 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | 10.04 | 3.295 | 6.743 | 5.353 | 8.54 | 512 | 187/182/186 | 349/353/363 | 0 |
| baseline: B vs A | humaneval | pass@1 | baseline/B | baseline/A | 0.4189 | 0.08772 | 0.3311 | 0.2412 | 0.4101 | 152 | 66/64/61 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | tokens per correct | baseline/B | baseline/A | 1740 | 4649 | -2909 | -6995 | -1263 | 152 | 66/64/61 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | generated tokens per correct | baseline/B | baseline/A | 710.4 | 1963 | -1252 | -2967 | -558.7 | 152 | 66/64/61 | 14/13/13 | 0 |
| baseline: B vs A | humaneval | seconds per correct | baseline/B | baseline/A | 9.113 | 26.85 | -17.74 | -40.83 | -8.353 | 152 | 66/64/61 | 14/13/13 | 0 |
| baseline: B vs A | mbpp | pass@1 | baseline/B | baseline/A | 0.337 | 0.1519 | 0.1852 | 0.1352 | 0.2324 | 360 | 121/118/125 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | tokens per correct | baseline/B | baseline/A | 1757 | 1586 | 171 | -277.4 | 588.2 | 360 | 121/118/125 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | generated tokens per correct | baseline/B | baseline/A | 764.4 | 641.3 | 123.2 | -106.1 | 379.4 | 360 | 121/118/125 | 55/51/58 | 0 |
| baseline: B vs A | mbpp | seconds per correct | baseline/B | baseline/A | 10.54 | 11.28 | -0.745 | -3.996 | 2.373 | 360 | 121/118/125 | 55/51/58 | 0 |
| baseline: B vs A | combined | pass@1 | baseline/B | baseline/A | 0.3613 | 0.1328 | 0.2285 | 0.1875 | 0.2702 | 512 | 187/182/186 | 69/64/71 | 0 |
| baseline: B vs A | combined | tokens per correct | baseline/B | baseline/A | 1750 | 2186 | -436.3 | -1039 | -24.31 | 512 | 187/182/186 | 69/64/71 | 0 |
| baseline: B vs A | combined | generated tokens per correct | baseline/B | baseline/A | 745.2 | 900.3 | -155.1 | -422.7 | 48.35 | 512 | 187/182/186 | 69/64/71 | 0 |
| baseline: B vs A | combined | seconds per correct | baseline/B | baseline/A | 10.04 | 14.33 | -4.294 | -8.141 | -1.563 | 512 | 187/182/186 | 69/64/71 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1184 | 0.4408 | -0.3224 | -0.4145 | -0.2325 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 722.1 | -722.1 | -877.6 | -613.8 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 281.4 | -281.4 | -346.6 | -234.2 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | 7.06 | 4.828 | 2.232 | -0.08744 | 7.063 | 152 | 18/18/18 | 70/64/67 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.2278 | 0.4926 | -0.2648 | -0.3222 | -0.2056 | 360 | 82/82/82 | 179/179/174 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 682.3 | -682.3 | -868.6 | -556.7 | 360 | 82/82/82 | 179/179/174 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 291.6 | -291.6 | -458.2 | -189.3 | 360 | 82/82/82 | 179/179/174 | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | 3.763 | 5.419 | -1.656 | -3.424 | -0.4165 | 360 | 82/82/82 | 179/179/174 | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0.1953 | 0.4772 | -0.2819 | -0.3268 | -0.235 | 512 | 100/100/100 | 249/243/241 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 692.9 | -692.9 | -830.5 | -594.5 | 512 | 100/100/100 | 249/243/241 | 0 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | 0 | 288.6 | -288.6 | -410.8 | -211 | 512 | 100/100/100 | 249/243/241 | 0 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | 4.357 | 5.254 | -0.8976 | -2.187 | 0.1845 | 512 | 100/100/100 | 249/243/241 | 0 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.1272 | 0.7149 | -0.5877 | -0.6601 | -0.511 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 8970 | 1953 | 7017 | 4283 | 1.257e+04 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 612.8 | 190.6 | 422.2 | 234.7 | 817.3 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 14.02 | 3.075 | 10.94 | 6.789 | 19.38 | 152 | 19/19/20 | 110/107/109 | 0 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | 0.1537 | 0.6694 | -0.5157 | -0.5676 | -0.4667 | 360 | 53/56/57 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | 6763 | 1867 | 4896 | 3566 | 6785 | 360 | 53/56/57 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | 445.7 | 181.7 | 264 | 161.8 | 397.4 | 360 | 53/56/57 | 246/240/237 | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | 11.22 | 3.108 | 8.116 | 5.883 | 11.33 | 360 | 53/56/57 | 246/240/237 | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.1458 | 0.6829 | -0.5371 | -0.5807 | -0.4961 | 512 | 72/75/77 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 7334 | 1894 | 5440 | 4217 | 7271 | 512 | 72/75/77 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 488.9 | 184.5 | 304.4 | 213.7 | 431.4 | 512 | 72/75/77 | 356/347/346 | 0 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 11.95 | 3.098 | 8.847 | 6.823 | 11.85 | 512 | 72/75/77 | 356/347/346 | 0 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 0.6579 | 0.7149 | -0.05702 | -0.1207 | 0.008772 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 3506 | 1953 | 1553 | 1258 | 1920 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 304.9 | 190.6 | 114.3 | 87.22 | 147.7 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 5.026 | 3.075 | 1.951 | 1.522 | 2.468 | 152 | 100/98/102 | 110/107/109 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | 0.6157 | 0.6694 | -0.0537 | -0.09444 | -0.01111 | 360 | 220/222/223 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | 3624 | 1867 | 1757 | 1505 | 2068 | 360 | 220/222/223 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | 365.9 | 181.7 | 184.2 | 63.82 | 356.8 | 360 | 220/222/223 | 246/240/237 | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | 5.939 | 3.108 | 2.831 | 1.557 | 4.659 | 360 | 220/222/223 | 246/240/237 | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 0.6283 | 0.6829 | -0.05469 | -0.08919 | -0.01821 | 512 | 320/320/325 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 3587 | 1894 | 1694 | 1487 | 1917 | 512 | 320/320/325 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 346.9 | 184.5 | 162.4 | 80.67 | 278.1 | 512 | 320/320/325 | 356/347/346 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 5.654 | 3.098 | 2.556 | 1.673 | 3.785 | 512 | 320/320/325 | 356/347/346 | 0 |
| few-shot: B vs A | humaneval | pass@1 | few-shot/B | few-shot/A | 0.6579 | 0.1272 | 0.5307 | 0.4496 | 0.6075 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | tokens per correct | few-shot/B | few-shot/A | 3506 | 8970 | -5464 | -1.093e+04 | -2800 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | generated tokens per correct | few-shot/B | few-shot/A | 304.9 | 612.8 | -307.9 | -695.7 | -127 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | humaneval | seconds per correct | few-shot/B | few-shot/A | 5.026 | 14.02 | -8.991 | -17.38 | -4.848 | 152 | 100/98/102 | 19/19/20 | 0 |
| few-shot: B vs A | mbpp | pass@1 | few-shot/B | few-shot/A | 0.6157 | 0.1537 | 0.462 | 0.4102 | 0.5111 | 360 | 220/222/223 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | tokens per correct | few-shot/B | few-shot/A | 3624 | 6763 | -3139 | -5015 | -1845 | 360 | 220/222/223 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | generated tokens per correct | few-shot/B | few-shot/A | 365.9 | 445.7 | -79.73 | -245.2 | 103.6 | 360 | 220/222/223 | 53/56/57 | 0 |
| few-shot: B vs A | mbpp | seconds per correct | few-shot/B | few-shot/A | 5.939 | 11.22 | -5.285 | -8.488 | -2.679 | 360 | 220/222/223 | 53/56/57 | 0 |
| few-shot: B vs A | combined | pass@1 | few-shot/B | few-shot/A | 0.6283 | 0.1458 | 0.4824 | 0.4427 | 0.5254 | 512 | 320/320/325 | 72/75/77 | 0 |
| few-shot: B vs A | combined | tokens per correct | few-shot/B | few-shot/A | 3587 | 7334 | -3747 | -5590 | -2567 | 512 | 320/320/325 | 72/75/77 | 0 |
| few-shot: B vs A | combined | generated tokens per correct | few-shot/B | few-shot/A | 346.9 | 488.9 | -142 | -281.8 | -14.45 | 512 | 320/320/325 | 72/75/77 | 0 |
| few-shot: B vs A | combined | seconds per correct | few-shot/B | few-shot/A | 5.654 | 11.95 | -6.291 | -9.341 | -4.18 | 512 | 320/320/325 | 72/75/77 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1184 | 0.739 | -0.6206 | -0.6996 | -0.5373 | 152 | 18/18/18 | 113/113/111 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1580 | -1580 | -1751 | -1445 | 152 | 18/18/18 | 113/113/111 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 168.6 | -168.6 | -193.5 | -147.9 | 152 | 18/18/18 | 113/113/111 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 7.06 | 3.263 | 3.797 | 1.694 | 8.64 | 152 | 18/18/18 | 113/113/111 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.2278 | 0.8222 | -0.5944 | -0.6454 | -0.5435 | 360 | 82/82/82 | 297/296/295 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1495 | -1495 | -1673 | -1366 | 360 | 82/82/82 | 297/296/295 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 228.2 | -228.2 | -378.5 | -118 | 360 | 82/82/82 | 297/296/295 | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 3.763 | 4.125 | -0.3622 | -2.026 | 0.9451 | 360 | 82/82/82 | 297/296/295 | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0.1953 | 0.7975 | -0.6022 | -0.6452 | -0.5592 | 512 | 100/100/100 | 410/409/406 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 1518 | -1518 | -1653 | -1408 | 512 | 100/100/100 | 410/409/406 | 0 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | 0 | 211.9 | -211.9 | -323.9 | -131.2 | 512 | 100/100/100 | 410/409/406 | 0 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | 4.357 | 3.889 | 0.468 | -0.8419 | 1.652 | 512 | 100/100/100 | 410/409/406 | 0 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.1118 | 0.8728 | -0.761 | -0.818 | -0.6974 | 152 | 19/16/16 | 133/129/136 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 2.536e+04 | 4280 | 2.108e+04 | 1.332e+04 | 3.829e+04 | 152 | 19/16/16 | 133/129/136 | 0 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 2.327e+04 | 3978 | 1.93e+04 | 1.206e+04 | 3.531e+04 | 152 | 19/16/16 | 133/129/136 | 0 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 217.8 | 37.19 | 180.7 | 112.4 | 332.2 | 152 | 19/16/16 | 133/129/136 | 0 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | 0.1593 | 0.762 | -0.6028 | -0.6481 | -0.5546 | 360 | 55/56/61 | 270/274/279 | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | 1.363e+04 | 3634 | 9999 | 7370 | 1.4e+04 | 360 | 55/56/61 | 270/274/279 | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | 1.276e+04 | 3460 | 9297 | 6805 | 1.301e+04 | 360 | 55/56/61 | 270/274/279 | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | 119.4 | 32.07 | 87.34 | 64.24 | 122 | 360 | 55/56/61 | 270/274/279 | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.1452 | 0.7949 | -0.6497 | -0.6875 | -0.6139 | 512 | 74/72/77 | 403/403/415 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 1.624e+04 | 3844 | 1.24e+04 | 9643 | 1.63e+04 | 512 | 74/72/77 | 403/403/415 | 0 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 1.509e+04 | 3628 | 1.146e+04 | 8880 | 1.511e+04 | 512 | 74/72/77 | 403/403/415 | 0 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 141.2 | 33.73 | 107.5 | 83.32 | 141.4 | 512 | 74/72/77 | 403/403/415 | 0 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.739 | 0.8728 | -0.1338 | -0.1908 | -0.08114 | 152 | 114/113/110 | 133/129/136 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 7582 | 4280 | 3302 | 2678 | 4082 | 152 | 114/113/110 | 133/129/136 | 0 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 7010 | 3978 | 3032 | 2430 | 3772 | 152 | 114/113/110 | 133/129/136 | 0 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 64.6 | 37.19 | 27.41 | 21.76 | 34.45 | 152 | 114/113/110 | 133/129/136 | 0 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | 0.5852 | 0.762 | -0.1769 | -0.2167 | -0.138 | 360 | 208/208/216 | 270/274/279 | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | 8061 | 3634 | 4427 | 3858 | 5101 | 360 | 208/208/216 | 270/274/279 | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | 7505 | 3460 | 4044 | 3503 | 4680 | 360 | 208/208/216 | 270/274/279 | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | 68.98 | 32.07 | 36.92 | 31.93 | 42.76 | 360 | 208/208/216 | 270/274/279 | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.6309 | 0.7949 | -0.1641 | -0.196 | -0.1322 | 512 | 322/321/326 | 403/403/415 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 7890 | 3844 | 4046 | 3605 | 4545 | 512 | 322/321/326 | 403/403/415 | 0 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 7328 | 3628 | 3700 | 3284 | 4175 | 512 | 322/321/326 | 403/403/415 | 0 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 67.41 | 33.73 | 33.68 | 29.8 | 38.07 | 512 | 322/321/326 | 403/403/415 | 0 |
| thinking: B vs A | humaneval | pass@1 | thinking/B | thinking/A | 0.739 | 0.1118 | 0.6272 | 0.5526 | 0.693 | 152 | 114/113/110 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | tokens per correct | thinking/B | thinking/A | 7582 | 2.536e+04 | -1.777e+04 | -3.489e+04 | -1.005e+04 | 152 | 114/113/110 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | generated tokens per correct | thinking/B | thinking/A | 7010 | 2.327e+04 | -1.626e+04 | -3.215e+04 | -9183 | 152 | 114/113/110 | 19/16/16 | 0 |
| thinking: B vs A | humaneval | seconds per correct | thinking/B | thinking/A | 64.6 | 217.8 | -153.2 | -303 | -86.99 | 152 | 114/113/110 | 19/16/16 | 0 |
| thinking: B vs A | mbpp | pass@1 | thinking/B | thinking/A | 0.5852 | 0.1593 | 0.4259 | 0.375 | 0.4741 | 360 | 208/208/216 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | tokens per correct | thinking/B | thinking/A | 8061 | 1.363e+04 | -5572 | -9324 | -3113 | 360 | 208/208/216 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | generated tokens per correct | thinking/B | thinking/A | 7505 | 1.276e+04 | -5253 | -8766 | -2953 | 360 | 208/208/216 | 55/56/61 | 0 |
| thinking: B vs A | mbpp | seconds per correct | thinking/B | thinking/A | 68.98 | 119.4 | -50.42 | -83.43 | -28.91 | 360 | 208/208/216 | 55/56/61 | 0 |
| thinking: B vs A | combined | pass@1 | thinking/B | thinking/A | 0.6309 | 0.1452 | 0.4857 | 0.446 | 0.5261 | 512 | 322/321/326 | 74/72/77 | 0 |
| thinking: B vs A | combined | tokens per correct | thinking/B | thinking/A | 7890 | 1.624e+04 | -8350 | -1.21e+04 | -5709 | 512 | 322/321/326 | 74/72/77 | 0 |
| thinking: B vs A | combined | generated tokens per correct | thinking/B | thinking/A | 7328 | 1.509e+04 | -7764 | -1.124e+04 | -5305 | 512 | 322/321/326 | 74/72/77 | 0 |
| thinking: B vs A | combined | seconds per correct | thinking/B | thinking/A | 67.41 | 141.2 | -73.83 | -106.4 | -50.7 | 512 | 322/321/326 | 74/72/77 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1184 | 0.7434 | -0.625 | -0.7018 | -0.5417 | 152 | 18/18/18 | 117/109/113 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 4080 | -4080 | -4594 | -3659 | 152 | 18/18/18 | 117/109/113 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3825 | -3825 | -4315 | -3415 | 152 | 18/18/18 | 117/109/113 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | 7.06 | 35.7 | -28.64 | -33.55 | -22.63 | 152 | 18/18/18 | 117/109/113 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.2278 | 0.6972 | -0.4694 | -0.5259 | -0.4083 | 360 | 82/82/82 | 241/247/265 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3911 | -3911 | -4273 | -3574 | 360 | 82/82/82 | 241/247/265 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3640 | -3640 | -3988 | -3315 | 360 | 82/82/82 | 241/247/265 | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | 3.763 | 34.48 | -30.72 | -33.87 | -27.74 | 360 | 82/82/82 | 241/247/265 | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0.1953 | 0.7109 | -0.5156 | -0.5625 | -0.4687 | 512 | 100/100/100 | 358/356/378 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3962 | -3962 | -4264 | -3701 | 512 | 100/100/100 | 358/356/378 | 0 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | 0 | 3696 | -3696 | -3987 | -3448 | 512 | 100/100/100 | 358/356/378 | 0 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | 4.357 | 34.85 | -30.49 | -33.08 | -28.11 | 512 | 100/100/100 | 358/356/378 | 0 |

## RQ3: thinking and few-shot against baseline and each other

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 0.7149 | 0.7412 | -0.02632 | -0.07681 | 0.02632 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 1953 | 715.6 | 1237 | 1105 | 1408 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 190.6 | 354.4 | -163.8 | -199.5 | -132.5 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 3.075 | 4.079 | -1.003 | -1.368 | -0.6738 | 152 | 110/107/109 | 113/110/115 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | 0.6694 | 0.6731 | -0.003704 | -0.03148 | 0.025 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | 1867 | 411.7 | 1455 | 1361 | 1569 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | 181.7 | 209.7 | -27.94 | -37.88 | -18.92 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | 3.108 | 2.929 | 0.1789 | 0.02838 | 0.3271 | 360 | 246/240/237 | 236/243/248 | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 0.6829 | 0.6934 | -0.01042 | -0.03582 | 0.01497 | 512 | 356/347/346 | 349/353/363 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 1894 | 508.3 | 1385 | 1299 | 1478 | 512 | 356/347/346 | 349/353/363 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 184.5 | 255.7 | -71.17 | -84.96 | -58.97 | 512 | 356/347/346 | 349/353/363 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 3.098 | 3.295 | -0.1967 | -0.3525 | -0.04727 | 512 | 356/347/346 | 349/353/363 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 0.8728 | 0.7412 | 0.1316 | 0.07018 | 0.1974 | 152 | 133/129/136 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 4280 | 715.6 | 3564 | 3057 | 4163 | 152 | 133/129/136 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 3978 | 354.4 | 3623 | 3124 | 4223 | 152 | 133/129/136 | 113/110/115 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 37.19 | 4.079 | 33.11 | 28.25 | 38.96 | 152 | 133/129/136 | 113/110/115 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | 0.762 | 0.6731 | 0.08889 | 0.05368 | 0.1241 | 360 | 270/274/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | 3634 | 411.7 | 3222 | 2891 | 3617 | 360 | 270/274/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | 3460 | 209.7 | 3251 | 2918 | 3650 | 360 | 270/274/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | 32.07 | 2.929 | 29.14 | 25.98 | 32.87 | 360 | 270/274/279 | 236/243/248 | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 0.7949 | 0.6934 | 0.1016 | 0.0703 | 0.1322 | 512 | 403/403/415 | 349/353/363 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 3844 | 508.3 | 3335 | 3041 | 3644 | 512 | 403/403/415 | 349/353/363 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 3628 | 255.7 | 3373 | 3075 | 3681 | 512 | 403/403/415 | 349/353/363 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 33.73 | 3.295 | 30.43 | 27.65 | 33.38 | 512 | 403/403/415 | 349/353/363 | 0 |
| C0: thinking vs few-shot | humaneval | pass@1 | thinking/C0 | few-shot/C0 | 0.8728 | 0.7149 | 0.1579 | 0.0943 | 0.2259 | 152 | 133/129/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | tokens per correct | thinking/C0 | few-shot/C0 | 4280 | 1953 | 2327 | 1823 | 2870 | 152 | 133/129/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | generated tokens per correct | thinking/C0 | few-shot/C0 | 3978 | 190.6 | 3787 | 3272 | 4392 | 152 | 133/129/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | humaneval | seconds per correct | thinking/C0 | few-shot/C0 | 37.19 | 3.075 | 34.12 | 29.18 | 40 | 152 | 133/129/136 | 110/107/109 | 0 |
| C0: thinking vs few-shot | mbpp | pass@1 | thinking/C0 | few-shot/C0 | 0.762 | 0.6694 | 0.09259 | 0.05741 | 0.1269 | 360 | 270/274/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | tokens per correct | thinking/C0 | few-shot/C0 | 3634 | 1867 | 1767 | 1460 | 2117 | 360 | 270/274/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | generated tokens per correct | thinking/C0 | few-shot/C0 | 3460 | 181.7 | 3279 | 2943 | 3678 | 360 | 270/274/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | mbpp | seconds per correct | thinking/C0 | few-shot/C0 | 32.07 | 3.108 | 28.96 | 25.81 | 32.73 | 360 | 270/274/279 | 246/240/237 | 0 |
| C0: thinking vs few-shot | combined | pass@1 | thinking/C0 | few-shot/C0 | 0.7949 | 0.6829 | 0.112 | 0.08008 | 0.1452 | 512 | 403/403/415 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | tokens per correct | thinking/C0 | few-shot/C0 | 3844 | 1894 | 1950 | 1688 | 2227 | 512 | 403/403/415 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | generated tokens per correct | thinking/C0 | few-shot/C0 | 3628 | 184.5 | 3444 | 3144 | 3755 | 512 | 403/403/415 | 356/347/346 | 0 |
| C0: thinking vs few-shot | combined | seconds per correct | thinking/C0 | few-shot/C0 | 33.73 | 3.098 | 30.63 | 27.85 | 33.58 | 512 | 403/403/415 | 356/347/346 | 0 |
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
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 0.6579 | 0.4189 | 0.239 | 0.1579 | 0.3246 | 152 | 100/98/102 | 66/64/61 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 3506 | 1740 | 1766 | 1353 | 2175 | 152 | 100/98/102 | 66/64/61 | 0 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 304.9 | 710.4 | -405.5 | -547.2 | -306.6 | 152 | 100/98/102 | 66/64/61 | 0 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 5.026 | 9.113 | -4.087 | -5.901 | -2.812 | 152 | 100/98/102 | 66/64/61 | 0 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | 0.6157 | 0.337 | 0.2787 | 0.2259 | 0.3315 | 360 | 220/222/223 | 121/118/125 | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | 3624 | 1757 | 1867 | 1529 | 2202 | 360 | 220/222/223 | 121/118/125 | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | 365.9 | 764.4 | -398.5 | -594.4 | -258.8 | 360 | 220/222/223 | 121/118/125 | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | 5.939 | 10.54 | -4.597 | -6.832 | -2.927 | 360 | 220/222/223 | 121/118/125 | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 0.6283 | 0.3613 | 0.2669 | 0.2246 | 0.3125 | 512 | 320/320/325 | 187/182/186 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 3587 | 1750 | 1837 | 1570 | 2083 | 512 | 320/320/325 | 187/182/186 | 0 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 346.9 | 745.2 | -398.3 | -526.2 | -298.3 | 512 | 320/320/325 | 187/182/186 | 0 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 5.654 | 10.04 | -4.384 | -5.88 | -3.181 | 512 | 320/320/325 | 187/182/186 | 0 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.739 | 0.4189 | 0.3202 | 0.2478 | 0.3904 | 152 | 114/113/110 | 66/64/61 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 7582 | 1740 | 5842 | 5019 | 6818 | 152 | 114/113/110 | 66/64/61 | 0 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 7010 | 710.4 | 6300 | 5507 | 7283 | 152 | 114/113/110 | 66/64/61 | 0 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 64.6 | 9.113 | 55.49 | 47.96 | 64.65 | 152 | 114/113/110 | 66/64/61 | 0 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | 0.5852 | 0.337 | 0.2481 | 0.2019 | 0.2954 | 360 | 208/208/216 | 121/118/125 | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | 8061 | 1757 | 6304 | 5613 | 7110 | 360 | 208/208/216 | 121/118/125 | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | 7505 | 764.4 | 6740 | 6050 | 7551 | 360 | 208/208/216 | 121/118/125 | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | 68.98 | 10.54 | 58.45 | 52.12 | 65.83 | 360 | 208/208/216 | 121/118/125 | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.6309 | 0.3613 | 0.2695 | 0.2318 | 0.3073 | 512 | 322/321/326 | 187/182/186 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 7890 | 1750 | 6139 | 5578 | 6719 | 512 | 322/321/326 | 187/182/186 | 0 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 7328 | 745.2 | 6583 | 6023 | 7158 | 512 | 322/321/326 | 187/182/186 | 0 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 67.41 | 10.04 | 57.38 | 52.23 | 62.68 | 512 | 322/321/326 | 187/182/186 | 0 |
| B: thinking vs few-shot | humaneval | pass@1 | thinking/B | few-shot/B | 0.739 | 0.6579 | 0.08114 | 0.006579 | 0.1579 | 152 | 114/113/110 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | tokens per correct | thinking/B | few-shot/B | 7582 | 3506 | 4076 | 3315 | 4964 | 152 | 114/113/110 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B | few-shot/B | 7010 | 304.9 | 6705 | 5912 | 7713 | 152 | 114/113/110 | 100/98/102 | 0 |
| B: thinking vs few-shot | humaneval | seconds per correct | thinking/B | few-shot/B | 64.6 | 5.026 | 59.57 | 52.12 | 68.93 | 152 | 114/113/110 | 100/98/102 | 0 |
| B: thinking vs few-shot | mbpp | pass@1 | thinking/B | few-shot/B | 0.5852 | 0.6157 | -0.03056 | -0.08336 | 0.02315 | 360 | 208/208/216 | 220/222/223 | 0 |
| B: thinking vs few-shot | mbpp | tokens per correct | thinking/B | few-shot/B | 8061 | 3624 | 4436 | 3748 | 5230 | 360 | 208/208/216 | 220/222/223 | 0 |
| B: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B | few-shot/B | 7505 | 365.9 | 7139 | 6431 | 7990 | 360 | 208/208/216 | 220/222/223 | 0 |
| B: thinking vs few-shot | mbpp | seconds per correct | thinking/B | few-shot/B | 68.98 | 5.939 | 63.04 | 56.55 | 70.91 | 360 | 208/208/216 | 220/222/223 | 0 |
| B: thinking vs few-shot | combined | pass@1 | thinking/B | few-shot/B | 0.6309 | 0.6283 | 0.002604 | -0.04167 | 0.04362 | 512 | 322/321/326 | 320/320/325 | 0 |
| B: thinking vs few-shot | combined | tokens per correct | thinking/B | few-shot/B | 7890 | 3587 | 4302 | 3779 | 4885 | 512 | 322/321/326 | 320/320/325 | 0 |
| B: thinking vs few-shot | combined | generated tokens per correct | thinking/B | few-shot/B | 7328 | 346.9 | 6981 | 6393 | 7590 | 512 | 322/321/326 | 320/320/325 | 0 |
| B: thinking vs few-shot | combined | seconds per correct | thinking/B | few-shot/B | 67.41 | 5.654 | 61.76 | 56.36 | 67.37 | 512 | 322/321/326 | 320/320/325 | 0 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.739 | 0.4408 | 0.2982 | 0.2193 | 0.3794 | 152 | 113/113/111 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1580 | 722.1 | 858 | 705.9 | 1006 | 152 | 113/113/111 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 168.6 | 281.4 | -112.7 | -167.4 | -74.57 | 152 | 113/113/111 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.263 | 4.828 | -1.565 | -2.461 | -0.9315 | 152 | 113/113/111 | 70/64/67 | 0 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.8222 | 0.4926 | 0.3296 | 0.2778 | 0.3824 | 360 | 297/296/295 | 179/179/174 | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1495 | 682.3 | 812.5 | 661.2 | 972.7 | 360 | 297/296/295 | 179/179/174 | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 228.2 | 291.6 | -63.43 | -198.5 | 79.09 | 360 | 297/296/295 | 179/179/174 | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 4.125 | 5.419 | -1.293 | -2.76 | 0.2029 | 360 | 297/296/295 | 179/179/174 | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.7975 | 0.4772 | 0.3203 | 0.2786 | 0.3659 | 512 | 410/409/406 | 249/243/241 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 1518 | 692.9 | 825.4 | 704.4 | 949.7 | 512 | 410/409/406 | 249/243/241 | 0 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 211.9 | 288.6 | -76.75 | -171.4 | 25.88 | 512 | 410/409/406 | 249/243/241 | 0 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 3.889 | 5.254 | -1.366 | -2.396 | -0.2769 | 512 | 410/409/406 | 249/243/241 | 0 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.7434 | 0.4408 | 0.3026 | 0.2346 | 0.3772 | 152 | 117/109/113 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 4080 | 722.1 | 3358 | 2976 | 3816 | 152 | 117/109/113 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3825 | 281.4 | 3543 | 3154 | 4004 | 152 | 117/109/113 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 35.7 | 4.828 | 30.88 | 27.35 | 35.13 | 152 | 117/109/113 | 70/64/67 | 0 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6972 | 0.4926 | 0.2046 | 0.1602 | 0.2509 | 360 | 241/247/265 | 179/179/174 | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3911 | 682.3 | 3229 | 2903 | 3569 | 360 | 241/247/265 | 179/179/174 | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3640 | 291.6 | 3349 | 3015 | 3689 | 360 | 241/247/265 | 179/179/174 | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | 34.48 | 5.419 | 29.06 | 26.01 | 32.25 | 360 | 241/247/265 | 179/179/174 | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.7109 | 0.4772 | 0.2337 | 0.1966 | 0.2721 | 512 | 358/356/378 | 249/243/241 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 3962 | 692.9 | 3269 | 3009 | 3531 | 512 | 358/356/378 | 249/243/241 | 0 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 3696 | 288.6 | 3408 | 3153 | 3672 | 512 | 358/356/378 | 249/243/241 | 0 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 34.85 | 5.254 | 29.6 | 27.14 | 32.06 | 512 | 358/356/378 | 249/243/241 | 0 |
| B_oracle: thinking vs few-shot | humaneval | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.7434 | 0.739 | 0.004386 | -0.07675 | 0.08772 | 152 | 117/109/113 | 113/113/111 | 0 |
| B_oracle: thinking vs few-shot | humaneval | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 4080 | 1580 | 2500 | 2101 | 2985 | 152 | 117/109/113 | 113/113/111 | 0 |
| B_oracle: thinking vs few-shot | humaneval | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3825 | 168.6 | 3656 | 3256 | 4138 | 152 | 117/109/113 | 113/113/111 | 0 |
| B_oracle: thinking vs few-shot | humaneval | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 35.7 | 3.263 | 32.44 | 28.75 | 36.93 | 152 | 117/109/113 | 113/113/111 | 0 |
| B_oracle: thinking vs few-shot | mbpp | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.6972 | 0.8222 | -0.125 | -0.1731 | -0.0787 | 360 | 241/247/265 | 297/296/295 | 0 |
| B_oracle: thinking vs few-shot | mbpp | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3911 | 1495 | 2416 | 2076 | 2776 | 360 | 241/247/265 | 297/296/295 | 0 |
| B_oracle: thinking vs few-shot | mbpp | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3640 | 228.2 | 3412 | 3072 | 3781 | 360 | 241/247/265 | 297/296/295 | 0 |
| B_oracle: thinking vs few-shot | mbpp | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 34.48 | 4.125 | 30.36 | 27.12 | 33.8 | 360 | 241/247/265 | 297/296/295 | 0 |
| B_oracle: thinking vs few-shot | combined | pass@1 | thinking/B_oracle | few-shot/B_oracle | 0.7109 | 0.7975 | -0.08659 | -0.1283 | -0.04232 | 512 | 358/356/378 | 410/409/406 | 0 |
| B_oracle: thinking vs few-shot | combined | tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3962 | 1518 | 2444 | 2175 | 2724 | 512 | 358/356/378 | 410/409/406 | 0 |
| B_oracle: thinking vs few-shot | combined | generated tokens per correct | thinking/B_oracle | few-shot/B_oracle | 3696 | 211.9 | 3485 | 3216 | 3766 | 512 | 358/356/378 | 410/409/406 | 0 |
| B_oracle: thinking vs few-shot | combined | seconds per correct | thinking/B_oracle | few-shot/B_oracle | 34.85 | 3.889 | 30.96 | 28.4 | 33.62 | 512 | 358/356/378 | 410/409/406 | 0 |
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
| 2048 | baseline | C0 | 0.6934 | 349/353/363 | 494.7 | 242.1 | 3.158 | 0.000651 |
| 2048 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 2048 | baseline | B | 0.3613 | 187/182/186 | 1646 | 640.7 | 8.977 | 0.001302 |
| 2048 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | baseline | B_oracle | 0.4772 | 249/243/241 | 634.8 | 230.6 | 4.663 | 0.001953 |
| 2048 | few-shot | C0 | 0.6829 | 356/347/346 | 1880 | 171.1 | 2.96 | 0.000651 |
| 2048 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 2048 | few-shot | B | 0.6283 | 320/320/325 | 3528 | 287.6 | 5.042 | 0.001302 |
| 2048 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | few-shot | B_oracle | 0.7975 | 410/409/406 | 1448 | 141.6 | 3.162 | 0.003906 |
| 2048 | thinking | C0 | 0.4323 | 227/209/228 | 4249 | 3853 | 35 | 0.5091 |
| 2048 | thinking | A | 0.1035 | 49/53/57 | 1.559e+04 | 1.397e+04 | 128.4 | 0.3385 |
| 2048 | thinking | B | 0.2637 | 130/134/141 | 1.025e+04 | 9181 | 82.98 | 0.3429 |
| 2048 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 2048 | thinking | B_oracle | 0.319 | 159/166/165 | 5750 | 5158 | 48.17 | 0.5182 |
| 4096 | baseline | C0 | 0.6934 | 349/353/363 | 496.7 | 244.1 | 3.177 | 0.000651 |
| 4096 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 4096 | baseline | B | 0.3613 | 187/182/186 | 1661 | 655.7 | 9.128 | 0.001302 |
| 4096 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | baseline | B_oracle | 0.4772 | 249/243/241 | 643.1 | 238.9 | 4.747 | 0.001953 |
| 4096 | few-shot | C0 | 0.6829 | 356/347/346 | 1882 | 173 | 2.979 | 0.000651 |
| 4096 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 4096 | few-shot | B | 0.6283 | 320/320/325 | 3536 | 296.1 | 5.13 | 0.001302 |
| 4096 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | few-shot | B_oracle | 0.7975 | 410/409/406 | 1458 | 151.6 | 3.266 | 0.003906 |
| 4096 | thinking | C0 | 0.6693 | 337/338/353 | 3744 | 3489 | 32.01 | 0.2038 |
| 4096 | thinking | A | 0.1341 | 69/69/68 | 1.514e+04 | 1.39e+04 | 128.8 | 0.1172 |
| 4096 | thinking | B | 0.515 | 275/261/255 | 7822 | 7187 | 65.52 | 0.1148 |
| 4096 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 4096 | thinking | B_oracle | 0.5827 | 298/295/302 | 4326 | 4002 | 37.52 | 0.1816 |
| 8192 | baseline | C0 | 0.6934 | 349/353/363 | 500.5 | 247.9 | 3.217 | 0.000651 |
| 8192 | baseline | A | 0.1328 | 69/64/71 | 2186 | 900.3 | 14.33 | 0 |
| 8192 | baseline | B | 0.3613 | 187/182/186 | 1690 | 685.5 | 9.432 | 0.001302 |
| 8192 | baseline | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | baseline | B_oracle | 0.4772 | 249/243/241 | 659.7 | 255.5 | 4.916 | 0.001953 |
| 8192 | few-shot | C0 | 0.6829 | 356/347/346 | 1886 | 176.8 | 3.019 | 0.000651 |
| 8192 | few-shot | A | 0.1458 | 72/75/77 | 7334 | 488.9 | 11.95 | 0 |
| 8192 | few-shot | B | 0.6283 | 320/320/325 | 3553 | 313 | 5.305 | 0.001302 |
| 8192 | few-shot | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | few-shot | B_oracle | 0.7975 | 410/409/406 | 1478 | 171.7 | 3.473 | 0.003906 |
| 8192 | thinking | C0 | 0.7767 | 393/393/407 | 3754 | 3534 | 32.7 | 0.03906 |
| 8192 | thinking | A | 0.1426 | 72/71/76 | 1.59e+04 | 1.474e+04 | 137.3 | 0.02604 |
| 8192 | thinking | B | 0.6152 | 314/315/316 | 7731 | 7164 | 65.7 | 0.02045 |
| 8192 | thinking | A_oracle | 0.1953 | 100/100/100 | 0 | 0 | 4.357 | 0 |
| 8192 | thinking | B_oracle | 0.7025 | 355/353/371 | 3961 | 3692 | 34.78 | 0.01432 |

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
| BO | thinking | 41 | 4749 | 3960 | 0.6951 | 0.6829 |

### Region categories and inline Python

A quotation only copies the prompt and is not a draft. An edited copy is mostly copied with some lines changed, and a new draft copies nothing; both are drafts. Inline counts are exploratory and never make a trace a draft: a fragment in the prompt is referenced, clear Python elsewhere is new, and a fragment valid in both languages is ambiguous.

| kind | config | traces | quotation_regions | edited_copy_regions | new_draft_regions | edited_copy_tokens | new_draft_tokens | inline_referenced | inline_new | inline_ambiguous | traces_with_inline_new |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 | thinking | 1536 | 0 | 0 | 27 | 0 | 815 | 1487 | 116 | 21639 | 50 |
| B | thinking | 1529 | 143 | 21 | 14 | 933 | 343 | 11739 | 2897 | 9139 | 262 |
| BO | thinking | 1536 | 363 | 43 | 27 | 1713 | 622 | 14855 | 2171 | 10663 | 356 |
