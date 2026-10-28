# Analysis summary

Run directories: runs/debug-01/run-1. Runs: 1. 3 tasks, 45 attempts. Bootstrap: 2000 draws, seed 680, resampling tasks with all their runs.

## Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation

Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, B from the stage-1 call to the B call less py2many (Decision 18).

| configuration | condition | subset | tasks | solved per run | pass@1 | pass@1, per run | pass@1, range | tokens per correct (total) | tokens per correct (total), per run | tokens per correct (total), range | tokens per correct (generated) | tokens per correct (generated), per run | tokens per correct (generated), range | seconds per correct | seconds per correct, per run | seconds per correct, range | wall seconds | wall seconds, per run | wall seconds, range | truncation rate | truncation rate, per run | truncation rate, range |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | humaneval | 3 | 3 | 1 | 1 | 1 to 1 | 350 | 350 | 350 to 350 | 157.7 | 157.7 | 157.7 to 157.7 | 2.073 | 2.073 | 2.073 to 2.073 | 1.545 | 1.545 | 1.545 to 1.545 | 0 | 0 | 0 to 0 |
| baseline | C0 | combined | 3 | 3 | 1 | 1 | 1 to 1 | 350 | 350 | 350 to 350 | 157.7 | 157.7 | 157.7 to 157.7 | 2.073 | 2.073 | 2.073 to 2.073 | 1.545 | 1.545 | 1.545 to 1.545 | 0 | 0 | 0 to 0 |
| baseline | A | humaneval | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 2.538 | 2.538 | 2.538 to 2.538 | 0 | 0 | 0 to 0 |
| baseline | A | combined | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 2.538 | 2.538 | 2.538 to 2.538 | 0 | 0 | 0 to 0 |
| baseline | B | humaneval | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 2.731 | 2.731 | 2.731 to 2.731 | 0 | 0 | 0 to 0 |
| baseline | B | combined | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 2.731 | 2.731 | 2.731 to 2.731 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | humaneval | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| baseline | A_oracle | combined | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| baseline | B_oracle | humaneval | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 656 | 656 | 656 to 656 | 170 | 170 | 170 to 170 | 4.405 | 4.405 | 4.405 to 4.405 | 1.397 | 1.397 | 1.397 to 1.397 | 0 | 0 | 0 to 0 |
| baseline | B_oracle | combined | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 656 | 656 | 656 to 656 | 170 | 170 | 170 to 170 | 4.405 | 4.405 | 4.405 to 4.405 | 1.397 | 1.397 | 1.397 to 1.397 | 0 | 0 | 0 to 0 |
| few-shot | C0 | humaneval | 3 | 3 | 1 | 1 | 1 to 1 | 758.7 | 758.7 | 758.7 to 758.7 | 58.33 | 58.33 | 58.33 to 58.33 | 1.33 | 1.33 | 1.33 to 1.33 | 0.7423 | 0.7423 | 0.7423 to 0.7423 | 0 | 0 | 0 to 0 |
| few-shot | C0 | combined | 3 | 3 | 1 | 1 | 1 to 1 | 758.7 | 758.7 | 758.7 to 758.7 | 58.33 | 58.33 | 58.33 to 58.33 | 1.33 | 1.33 | 1.33 to 1.33 | 0.7423 | 0.7423 | 0.7423 to 0.7423 | 0 | 0 | 0 to 0 |
| few-shot | A | humaneval | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 2116 | 2116 | 2116 to 2116 | 153 | 153 | 153 to 153 | 5.02 | 5.02 | 5.02 to 5.02 | 1.947 | 1.947 | 1.947 to 1.947 | 0 | 0 | 0 to 0 |
| few-shot | A | combined | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 2116 | 2116 | 2116 to 2116 | 153 | 153 | 153 to 153 | 5.02 | 5.02 | 5.02 to 5.02 | 1.947 | 1.947 | 1.947 to 1.947 | 0 | 0 | 0 to 0 |
| few-shot | B | humaneval | 3 | 3 | 1 | 1 | 1 to 1 | 1496 | 1496 | 1496 to 1496 | 112.7 | 112.7 | 112.7 to 112.7 | 2.367 | 2.367 | 2.367 to 2.367 | 2.236 | 2.236 | 2.236 to 2.236 | 0 | 0 | 0 to 0 |
| few-shot | B | combined | 3 | 3 | 1 | 1 | 1 to 1 | 1496 | 1496 | 1496 to 1496 | 112.7 | 112.7 | 112.7 to 112.7 | 2.367 | 2.367 | 2.367 to 2.367 | 2.236 | 2.236 | 2.236 to 2.236 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | humaneval | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| few-shot | A_oracle | combined | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | humaneval | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 2346 | 2346 | 2346 to 2346 | 168 | 168 | 168 to 168 | 5.084 | 5.084 | 5.084 to 5.084 | 1.494 | 1.494 | 1.494 to 1.494 | 0 | 0 | 0 to 0 |
| few-shot | B_oracle | combined | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 2346 | 2346 | 2346 to 2346 | 168 | 168 | 168 to 168 | 5.084 | 5.084 | 5.084 to 5.084 | 1.494 | 1.494 | 1.494 to 1.494 | 0 | 0 | 0 to 0 |
| thinking | C0 | humaneval | 3 | 3 | 1 | 1 | 1 to 1 | 2851 | 2851 | 2851 to 2851 | 2662 | 2662 | 2662 to 2662 | 24.84 | 24.84 | 24.84 to 24.84 | 24.32 | 24.32 | 24.32 to 24.32 | 0 | 0 | 0 to 0 |
| thinking | C0 | combined | 3 | 3 | 1 | 1 | 1 to 1 | 2851 | 2851 | 2851 to 2851 | 2662 | 2662 | 2662 to 2662 | 24.84 | 24.84 | 24.84 to 24.84 | 24.32 | 24.32 | 24.32 to 24.32 | 0 | 0 | 0 to 0 |
| thinking | A | humaneval | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 5340 | 5340 | 5340 to 5340 | 4793 | 4793 | 4793 to 4793 | 45.81 | 45.81 | 45.81 to 45.81 | 15.77 | 15.77 | 15.77 to 15.77 | 0 | 0 | 0 to 0 |
| thinking | A | combined | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 5340 | 5340 | 5340 to 5340 | 4793 | 4793 | 4793 to 4793 | 45.81 | 45.81 | 45.81 to 45.81 | 15.77 | 15.77 | 15.77 to 15.77 | 0 | 0 | 0 to 0 |
| thinking | B | humaneval | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 8576 | 8576 | 8576 to 8576 | 7536 | 7536 | 7536 to 7536 | 70.38 | 70.38 | 70.38 to 70.38 | 23.53 | 23.53 | 23.53 to 23.53 | 0 | 0 | 0 to 0 |
| thinking | B | combined | 3 | 1 | 0.3333 | 0.3333 | 0.3333 to 0.3333 | 8576 | 8576 | 8576 to 8576 | 7536 | 7536 | 7536 to 7536 | 70.38 | 70.38 | 70.38 to 70.38 | 23.53 | 23.53 | 23.53 to 23.53 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | humaneval | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| thinking | A_oracle | combined | 3 | 0 | 0 | 0 | 0 to 0 |  | - |  |  | - |  |  | - |  | 1.296 | 1.296 | 1.296 to 1.296 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | humaneval | 3 | 2 | 0.6667 | 0.6667 | 0.6667 to 0.6667 | 2991 | 2991 | 2991 to 2991 | 2754 | 2754 | 2754 to 2754 | 26.19 | 26.19 | 26.19 to 26.19 | 17.34 | 17.34 | 17.34 to 17.34 | 0 | 0 | 0 to 0 |
| thinking | B_oracle | combined | 3 | 2 | 0.6667 | 0.6667 | 0.6667 to 0.6667 | 2991 | 2991 | 2991 to 2991 | 2754 | 2754 | 2754 to 2754 | 26.19 | 26.19 | 26.19 to 26.19 | 17.34 | 17.34 | 17.34 to 17.34 | 0 | 0 | 0 to 0 |

## Tokens by kind

Totals, and the median over tasks of a task's mean over its runs.

| configuration | condition | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|
| baseline | C0 | 577 | 0 | 473 | 176 | 0 | 179 |
| baseline | A | 559 | 0 | 388 | 177 | 0 | 130 |
| baseline | B | 1059 | 0 | 592 | 359 | 0 | 208 |
| baseline | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| baseline | B_oracle | 486 | 0 | 170 | 168 | 0 | 59 |
| few-shot | C0 | 2101 | 0 | 175 | 684 | 0 | 59 |
| few-shot | A | 1963 | 0 | 153 | 645 | 0 | 54 |
| few-shot | B | 4150 | 0 | 338 | 1404 | 0 | 117 |
| few-shot | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| few-shot | B_oracle | 2178 | 0 | 168 | 732 | 0 | 63 |
| thinking | C0 | 565 | 7505 | 482 | 172 | 2016 | 186 |
| thinking | A | 547 | 4492 | 301 | 173 | 1040 | 92 |
| thinking | B | 1040 | 7043 | 493 | 368 | 1581 | 116 |
| thinking | A_oracle | 0 | 0 | 0 | 0 | 0 | 0 |
| thinking | B_oracle | 474 | 5310 | 198 | 164 | 1927 | 64 |

## Tokens by stage (per call)

Each condition's tokens split into its LLM calls, as totals and per-task medians.

| configuration | condition | call | calls | input total | reasoning total | output total | input median per task | reasoning median per task | output median per task |
|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | C0 | 3 | 577 | 0 | 473 | 176 | 0 | 179 |
| baseline | A | S1 | 3 | 559 | 0 | 388 | 177 | 0 | 130 |
| baseline | B | S1 | 3 | 559 | 0 | 388 | 177 | 0 | 130 |
| baseline | B | B | 3 | 500 | 0 | 204 | 168 | 0 | 59 |
| baseline | B_oracle | BO | 3 | 486 | 0 | 170 | 168 | 0 | 59 |
| few-shot | C0 | C0 | 3 | 2101 | 0 | 175 | 684 | 0 | 59 |
| few-shot | A | S1 | 3 | 1963 | 0 | 153 | 645 | 0 | 54 |
| few-shot | B | S1 | 3 | 1963 | 0 | 153 | 645 | 0 | 54 |
| few-shot | B | B | 3 | 2187 | 0 | 185 | 732 | 0 | 63 |
| few-shot | B_oracle | BO | 3 | 2178 | 0 | 168 | 732 | 0 | 63 |
| thinking | C0 | C0 | 3 | 565 | 7505 | 482 | 172 | 2016 | 186 |
| thinking | A | S1 | 3 | 547 | 4492 | 301 | 173 | 1040 | 92 |
| thinking | B | S1 | 3 | 547 | 4492 | 301 | 173 | 1040 | 92 |
| thinking | B | B | 3 | 493 | 2551 | 192 | 164 | 747 | 60 |
| thinking | B_oracle | BO | 3 | 474 | 5310 | 198 | 164 | 1927 | 64 |

## Time by stage

Test seconds are measured but not charged; every other stage is charged.

| configuration | condition | prefill total s | decode total s | annotation total s | transpile total s | compile total s | test total s | prefill mean s per attempt | decode mean s per attempt | annotation mean s per attempt | transpile mean s per attempt | compile mean s per attempt | test mean s per attempt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | C0 | 0.1518 | 4.108 | 0 | 0 | 1.959 | 0.05692 | 0.0506 | 1.369 | 0 | 0 | 0.6529 | 0.01897 |
| baseline | A | 0.1579 | 3.378 | 1.254 | 0.3505 | 1.036 | 0 | 0.05263 | 1.126 | 0.4181 | 0.1168 | 0.3454 | 0 |
| baseline | B | 0.2937 | 5.136 | 1.254 | 0 | 1.607 | 0 | 0.09791 | 1.712 | 0.4181 | 0 | 0.5358 | 0 |
| baseline | A_oracle | 0 | 0 | 1.153 | 0.3501 | 1.034 | 0 | 0 | 0 | 0.3844 | 0.1167 | 0.3447 | 0 |
| baseline | B_oracle | 0.1346 | 1.461 | 1.153 | 0 | 1.656 | 0.01982 | 0.04486 | 0.4871 | 0.3844 | 0 | 0.5519 | 0.006608 |
| few-shot | C0 | 0.5011 | 1.532 | 0 | 0 | 1.958 | 0.07491 | 0.167 | 0.5106 | 0 | 0 | 0.6526 | 0.02497 |
| few-shot | A | 0.4872 | 1.327 | 1.202 | 0.3503 | 1.653 | 0.01977 | 0.1624 | 0.4424 | 0.4007 | 0.1168 | 0.551 | 0.00659 |
| few-shot | B | 0.9867 | 2.955 | 1.202 | 0 | 1.957 | 0.05829 | 0.3289 | 0.9851 | 0.4007 | 0 | 0.6524 | 0.01943 |
| few-shot | A_oracle | 0 | 0 | 1.153 | 0.3501 | 1.034 | 0 | 0 | 0 | 0.3844 | 0.1167 | 0.3447 | 0 |
| few-shot | B_oracle | 0.5055 | 1.468 | 1.153 | 0 | 1.958 | 0.2057 | 0.1685 | 0.4893 | 0.3844 | 0 | 0.6525 | 0.06858 |
| thinking | C0 | 0.1513 | 72.41 | 0 | 0 | 1.958 | 0.05831 | 0.05043 | 24.14 | 0 | 0 | 0.6528 | 0.01944 |
| thinking | A | 0.1464 | 42.98 | 1.204 | 0.3499 | 1.136 | 0.01844 | 0.0488 | 14.33 | 0.4012 | 0.1166 | 0.3786 | 0.006147 |
| thinking | B | 0.2827 | 67.23 | 1.204 | 0 | 1.657 | 0.01967 | 0.09425 | 22.41 | 0.4012 | 0 | 0.5522 | 0.006558 |
| thinking | A_oracle | 0 | 0 | 1.153 | 0.3501 | 1.034 | 0 | 0 | 0 | 0.3844 | 0.1167 | 0.3447 | 0 |
| thinking | B_oracle | 0.1456 | 49.28 | 1.153 | 0 | 1.808 | 0.03874 | 0.04852 | 16.43 | 0.3844 | 0 | 0.6026 | 0.01291 |

## Tasks never solved (any condition, configuration or run)

For hand inspection (§4.1). Harness defects are marked from harness_validation.csv when it exists.

_none_

## Stage-1 pass rate

Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure.

| configuration | stage-1 attempts | Python ran | Python passed | pass rate | pass rate, per run | pass rate, range |
|---|---|---|---|---|---|---|
| baseline | 3 | 3 | 2 | 0.6667 | 0.6667 | 0.6667 to 0.6667 |
| few-shot | 3 | 3 | 3 | 1 | 1 | 1 to 1 |
| thinking | 3 | 3 | 3 | 1 | 1 | 1 to 1 |

## Support rate

Share of py2many runs that produced C++, for the reference and for stage-1 inputs.

| input | configuration | transpiles | ok | support rate | rejections by reason |
|---|---|---|---|---|---|
| S1 | baseline | 3 | 2 | 0.6667 | failed: 1 |
| S1 | few-shot | 3 | 3 | 1 |  |
| S1 | thinking | 3 | 2 | 0.6667 | failed: 1 |
| reference | - | 3 | 2 | 0.6667 | failed: 1 |

## Annotation status

RightTyper outcome on the reference and on stage-1 inputs; missing > 0 counts inputs that still lack an annotation.

| input | configuration | annotations | annotated | unannotated | missing > 0 | unannotated by reason |
|---|---|---|---|---|---|---|
| S1 | baseline | 3 | 3 | 0 | 0 |  |
| S1 | few-shot | 3 | 3 | 0 | 0 |  |
| S1 | thinking | 3 | 3 | 0 | 0 |  |
| reference | - | 3 | 3 | 0 | 0 |  |

## Adapter diagnostic

C++ that failed to compile: how much compiled on its own.

| condition | configuration | compile errors | standalone compiles, adapted TU fails | standalone also fails | not diagnosed |
|---|---|---|---|---|---|
| A | baseline | 2 | 0 | 2 | 0 |
| A | few-shot | 2 | 0 | 2 | 0 |
| A | thinking | 1 | 0 | 1 | 0 |
| A_oracle | - | 2 | 0 | 2 | 0 |
| B | baseline | 3 | 0 | 0 | 3 |
| B | thinking | 2 | 0 | 0 | 2 |
| B_oracle | baseline | 2 | 0 | 0 | 2 |
| B_oracle | thinking | 1 | 0 | 0 | 1 |

## Stage-1 outcome breakdown

Attempts by (stage-1 Python ok, C++ ok), with their tokens.

| configuration | condition | stage-1 Python ok | C++ ok | attempts | tokens |
|---|---|---|---|---|---|
| baseline | A | True | False | 2 | 640 |
| baseline | A | False | False | 1 | 307 |
| baseline | B | True | False | 2 | 1059 |
| baseline | B | False | False | 1 | 592 |
| few-shot | A | True | True | 1 | 664 |
| few-shot | A | True | False | 2 | 1452 |
| few-shot | B | True | True | 3 | 4488 |
| thinking | A | True | True | 1 | 1096 |
| thinking | A | True | False | 2 | 4244 |
| thinking | B | True | True | 1 | 1995 |
| thinking | B | True | False | 2 | 6581 |

## Silent repair rate

B attempts that pass although their stage-1 Python ran and failed.

| configuration | B attempts after a failed stage-1 Python | silent repair rate |
|---|---|---|
| baseline | 1 | 0 |
| few-shot | 0 |  |
| thinking | 0 |  |

## RQ1: C0 call vs S1 call

Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. Differences are x minus y with a paired bootstrap 95% CI over tasks.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: C0 call vs S1 call | humaneval | pass@1 | baseline/C0 | baseline/S1 | 1 | 0.6667 | 0.3333 | 0 | 1 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | humaneval | tokens per correct | baseline/C0 | baseline/S1 | 350 | 473.5 | -123.5 | -593.7 | 65 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per correct | baseline/C0 | baseline/S1 | 157.7 | 194 | -36.33 | -225.7 | 43 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | humaneval | seconds per correct | baseline/C0 | baseline/S1 | 1.42 | 1.768 | -0.3478 | -2.079 | 0.359 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | humaneval | tokens per call | baseline/C0 | baseline/S1 | 350 | 315.7 | 34.33 | -10 | 65 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | humaneval | generated tokens per call | baseline/C0 | baseline/S1 | 157.7 | 129.3 | 28.33 | -7 | 49 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | humaneval | seconds per call | baseline/C0 | baseline/S1 | 1.42 | 1.179 | 0.2415 | -0.05938 | 0.4248 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | mbpp | pass@1 | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per correct | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per correct | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per correct | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | tokens per call | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | generated tokens per call | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | mbpp | seconds per call | baseline/C0 | baseline/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: C0 call vs S1 call | combined | pass@1 | baseline/C0 | baseline/S1 | 1 | 0.6667 | 0.3333 | 0 | 1 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | combined | tokens per correct | baseline/C0 | baseline/S1 | 350 | 473.5 | -123.5 | -593.7 | 65 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | combined | generated tokens per correct | baseline/C0 | baseline/S1 | 157.7 | 194 | -36.33 | -225.7 | 43 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | combined | seconds per correct | baseline/C0 | baseline/S1 | 1.42 | 1.768 | -0.3478 | -2.079 | 0.359 | 3 | 3 | 2 | 72 |
| baseline: C0 call vs S1 call | combined | tokens per call | baseline/C0 | baseline/S1 | 350 | 315.7 | 34.33 | -10 | 65 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | combined | generated tokens per call | baseline/C0 | baseline/S1 | 157.7 | 129.3 | 28.33 | -7 | 49 | 3 | 3 | 2 | 0 |
| baseline: C0 call vs S1 call | combined | seconds per call | baseline/C0 | baseline/S1 | 1.42 | 1.179 | 0.2415 | -0.05938 | 0.4248 | 3 | 3 | 2 | 0 |
| few-shot: C0 call vs S1 call | humaneval | pass@1 | few-shot/C0 | few-shot/S1 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per correct | few-shot/C0 | few-shot/S1 | 758.7 | 705.3 | 53.33 | 42 | 67 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per correct | few-shot/C0 | few-shot/S1 | 58.33 | 51 | 7.333 | 5 | 12 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per correct | few-shot/C0 | few-shot/S1 | 0.6776 | 0.6048 | 0.07283 | 0.04705 | 0.1162 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | tokens per call | few-shot/C0 | few-shot/S1 | 758.7 | 705.3 | 53.33 | 42 | 67 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | generated tokens per call | few-shot/C0 | few-shot/S1 | 58.33 | 51 | 7.333 | 5 | 12 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | humaneval | seconds per call | few-shot/C0 | few-shot/S1 | 0.6776 | 0.6048 | 0.07283 | 0.04705 | 0.1162 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | mbpp | pass@1 | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per correct | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per correct | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per correct | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | tokens per call | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | generated tokens per call | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | mbpp | seconds per call | few-shot/C0 | few-shot/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: C0 call vs S1 call | combined | pass@1 | few-shot/C0 | few-shot/S1 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per correct | few-shot/C0 | few-shot/S1 | 758.7 | 705.3 | 53.33 | 42 | 67 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per correct | few-shot/C0 | few-shot/S1 | 58.33 | 51 | 7.333 | 5 | 12 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per correct | few-shot/C0 | few-shot/S1 | 0.6776 | 0.6048 | 0.07283 | 0.04705 | 0.1162 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | tokens per call | few-shot/C0 | few-shot/S1 | 758.7 | 705.3 | 53.33 | 42 | 67 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | generated tokens per call | few-shot/C0 | few-shot/S1 | 58.33 | 51 | 7.333 | 5 | 12 | 3 | 3 | 3 | 0 |
| few-shot: C0 call vs S1 call | combined | seconds per call | few-shot/C0 | few-shot/S1 | 0.6776 | 0.6048 | 0.07283 | 0.04705 | 0.1162 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | pass@1 | thinking/C0 | thinking/S1 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per correct | thinking/C0 | thinking/S1 | 2851 | 1780 | 1071 | -571 | 3434 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per correct | thinking/C0 | thinking/S1 | 2662 | 1598 | 1065 | -570 | 3437 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per correct | thinking/C0 | thinking/S1 | 24.19 | 14.37 | 9.812 | -5.326 | 31.86 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | tokens per call | thinking/C0 | thinking/S1 | 2851 | 1780 | 1071 | -571 | 3434 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | generated tokens per call | thinking/C0 | thinking/S1 | 2662 | 1598 | 1065 | -570 | 3437 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | humaneval | seconds per call | thinking/C0 | thinking/S1 | 24.19 | 14.37 | 9.812 | -5.326 | 31.86 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | mbpp | pass@1 | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per correct | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per correct | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per correct | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | tokens per call | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | generated tokens per call | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | mbpp | seconds per call | thinking/C0 | thinking/S1 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: C0 call vs S1 call | combined | pass@1 | thinking/C0 | thinking/S1 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per correct | thinking/C0 | thinking/S1 | 2851 | 1780 | 1071 | -571 | 3434 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per correct | thinking/C0 | thinking/S1 | 2662 | 1598 | 1065 | -570 | 3437 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per correct | thinking/C0 | thinking/S1 | 24.19 | 14.37 | 9.812 | -5.326 | 31.86 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | tokens per call | thinking/C0 | thinking/S1 | 2851 | 1780 | 1071 | -571 | 3434 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | generated tokens per call | thinking/C0 | thinking/S1 | 2662 | 1598 | 1065 | -570 | 3437 | 3 | 3 | 3 | 0 |
| thinking: C0 call vs S1 call | combined | seconds per call | thinking/C0 | thinking/S1 | 24.19 | 14.37 | 9.812 | -5.326 | 31.86 | 3 | 3 | 3 | 0 |

## RQ2: does annotation or translation help?

A and B against C0; A_oracle against B_oracle.

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline: A vs C0 | humaneval | pass@1 | baseline/A | baseline/C0 | 0 | 1 | -1 | -1 | -1 | 3 | 0 | 3 | 0 |
| baseline: A vs C0 | humaneval | tokens per correct | baseline/A | baseline/C0 | nan | 350 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A vs C0 | humaneval | generated tokens per correct | baseline/A | baseline/C0 | nan | 157.7 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A vs C0 | humaneval | seconds per correct | baseline/A | baseline/C0 | nan | 2.073 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A vs C0 | mbpp | pass@1 | baseline/A | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A vs C0 | mbpp | tokens per correct | baseline/A | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A vs C0 | mbpp | generated tokens per correct | baseline/A | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A vs C0 | mbpp | seconds per correct | baseline/A | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A vs C0 | combined | pass@1 | baseline/A | baseline/C0 | 0 | 1 | -1 | -1 | -1 | 3 | 0 | 3 | 0 |
| baseline: A vs C0 | combined | tokens per correct | baseline/A | baseline/C0 | nan | 350 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A vs C0 | combined | generated tokens per correct | baseline/A | baseline/C0 | nan | 157.7 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A vs C0 | combined | seconds per correct | baseline/A | baseline/C0 | nan | 2.073 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | humaneval | pass@1 | baseline/B | baseline/C0 | 0 | 1 | -1 | -1 | -1 | 3 | 0 | 3 | 0 |
| baseline: B vs C0 | humaneval | tokens per correct | baseline/B | baseline/C0 | nan | 350 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | humaneval | generated tokens per correct | baseline/B | baseline/C0 | nan | 157.7 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | humaneval | seconds per correct | baseline/B | baseline/C0 | nan | 2.073 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | mbpp | pass@1 | baseline/B | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: B vs C0 | mbpp | tokens per correct | baseline/B | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: B vs C0 | mbpp | generated tokens per correct | baseline/B | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: B vs C0 | mbpp | seconds per correct | baseline/B | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: B vs C0 | combined | pass@1 | baseline/B | baseline/C0 | 0 | 1 | -1 | -1 | -1 | 3 | 0 | 3 | 0 |
| baseline: B vs C0 | combined | tokens per correct | baseline/B | baseline/C0 | nan | 350 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | combined | generated tokens per correct | baseline/B | baseline/C0 | nan | 157.7 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: B vs C0 | combined | seconds per correct | baseline/B | baseline/C0 | nan | 2.073 | nan | nan | nan | 3 | 0 | 3 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | pass@1 | baseline/A_oracle | baseline/B_oracle | 0 | 0.3333 | -0.3333 | -1 | 0 | 3 | 0 | 1 | 0 |
| baseline: A_oracle vs B_oracle | humaneval | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 656 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 170 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| baseline: A_oracle vs B_oracle | humaneval | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | 4.405 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| baseline: A_oracle vs B_oracle | mbpp | pass@1 | baseline/A_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A_oracle vs B_oracle | mbpp | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A_oracle vs B_oracle | mbpp | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A_oracle vs B_oracle | mbpp | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| baseline: A_oracle vs B_oracle | combined | pass@1 | baseline/A_oracle | baseline/B_oracle | 0 | 0.3333 | -0.3333 | -1 | 0 | 3 | 0 | 1 | 0 |
| baseline: A_oracle vs B_oracle | combined | tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 656 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| baseline: A_oracle vs B_oracle | combined | generated tokens per correct | baseline/A_oracle | baseline/B_oracle | nan | 170 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| baseline: A_oracle vs B_oracle | combined | seconds per correct | baseline/A_oracle | baseline/B_oracle | nan | 4.405 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A vs C0 | humaneval | pass@1 | few-shot/A | few-shot/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| few-shot: A vs C0 | humaneval | tokens per correct | few-shot/A | few-shot/C0 | 2116 | 758.7 | 1357 | -42 | 1357 | 3 | 1 | 3 | 599 |
| few-shot: A vs C0 | humaneval | generated tokens per correct | few-shot/A | few-shot/C0 | 153 | 58.33 | 94.67 | -5 | 107.7 | 3 | 1 | 3 | 599 |
| few-shot: A vs C0 | humaneval | seconds per correct | few-shot/A | few-shot/C0 | 5.02 | 1.33 | 3.689 | 0.4867 | 3.848 | 3 | 1 | 3 | 599 |
| few-shot: A vs C0 | mbpp | pass@1 | few-shot/A | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A vs C0 | mbpp | tokens per correct | few-shot/A | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A vs C0 | mbpp | generated tokens per correct | few-shot/A | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A vs C0 | mbpp | seconds per correct | few-shot/A | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A vs C0 | combined | pass@1 | few-shot/A | few-shot/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| few-shot: A vs C0 | combined | tokens per correct | few-shot/A | few-shot/C0 | 2116 | 758.7 | 1357 | -42 | 1357 | 3 | 1 | 3 | 599 |
| few-shot: A vs C0 | combined | generated tokens per correct | few-shot/A | few-shot/C0 | 153 | 58.33 | 94.67 | -5 | 107.7 | 3 | 1 | 3 | 599 |
| few-shot: A vs C0 | combined | seconds per correct | few-shot/A | few-shot/C0 | 5.02 | 1.33 | 3.689 | 0.4867 | 3.848 | 3 | 1 | 3 | 599 |
| few-shot: B vs C0 | humaneval | pass@1 | few-shot/B | few-shot/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | humaneval | tokens per correct | few-shot/B | few-shot/C0 | 1496 | 758.7 | 737.3 | 681 | 803 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | humaneval | generated tokens per correct | few-shot/B | few-shot/C0 | 112.7 | 58.33 | 54.33 | 22 | 83 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | humaneval | seconds per correct | few-shot/B | few-shot/C0 | 2.367 | 1.33 | 1.037 | 0.7614 | 1.322 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | mbpp | pass@1 | few-shot/B | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: B vs C0 | mbpp | tokens per correct | few-shot/B | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: B vs C0 | mbpp | generated tokens per correct | few-shot/B | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: B vs C0 | mbpp | seconds per correct | few-shot/B | few-shot/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: B vs C0 | combined | pass@1 | few-shot/B | few-shot/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | combined | tokens per correct | few-shot/B | few-shot/C0 | 1496 | 758.7 | 737.3 | 681 | 803 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | combined | generated tokens per correct | few-shot/B | few-shot/C0 | 112.7 | 58.33 | 54.33 | 22 | 83 | 3 | 3 | 3 | 0 |
| few-shot: B vs C0 | combined | seconds per correct | few-shot/B | few-shot/C0 | 2.367 | 1.33 | 1.037 | 0.7614 | 1.322 | 3 | 3 | 3 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0 | 0.3333 | -0.3333 | -1 | 0 | 3 | 0 | 1 | 0 |
| few-shot: A_oracle vs B_oracle | humaneval | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 2346 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 168 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A_oracle vs B_oracle | humaneval | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 5.084 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A_oracle vs B_oracle | mbpp | pass@1 | few-shot/A_oracle | few-shot/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A_oracle vs B_oracle | mbpp | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| few-shot: A_oracle vs B_oracle | combined | pass@1 | few-shot/A_oracle | few-shot/B_oracle | 0 | 0.3333 | -0.3333 | -1 | 0 | 3 | 0 | 1 | 0 |
| few-shot: A_oracle vs B_oracle | combined | tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 2346 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A_oracle vs B_oracle | combined | generated tokens per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 168 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| few-shot: A_oracle vs B_oracle | combined | seconds per correct | few-shot/A_oracle | few-shot/B_oracle | nan | 5.084 | nan | nan | nan | 3 | 0 | 1 | 2000 |
| thinking: A vs C0 | humaneval | pass@1 | thinking/A | thinking/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| thinking: A vs C0 | humaneval | tokens per correct | thinking/A | thinking/C0 | 5340 | 2851 | 2489 | -3434 | 3893 | 3 | 1 | 3 | 599 |
| thinking: A vs C0 | humaneval | generated tokens per correct | thinking/A | thinking/C0 | 4793 | 2662 | 2131 | -3437 | 3548 | 3 | 1 | 3 | 599 |
| thinking: A vs C0 | humaneval | seconds per correct | thinking/A | thinking/C0 | 45.81 | 24.84 | 20.97 | -31.38 | 33.43 | 3 | 1 | 3 | 599 |
| thinking: A vs C0 | mbpp | pass@1 | thinking/A | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A vs C0 | mbpp | tokens per correct | thinking/A | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A vs C0 | mbpp | generated tokens per correct | thinking/A | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A vs C0 | mbpp | seconds per correct | thinking/A | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A vs C0 | combined | pass@1 | thinking/A | thinking/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| thinking: A vs C0 | combined | tokens per correct | thinking/A | thinking/C0 | 5340 | 2851 | 2489 | -3434 | 3893 | 3 | 1 | 3 | 599 |
| thinking: A vs C0 | combined | generated tokens per correct | thinking/A | thinking/C0 | 4793 | 2662 | 2131 | -3437 | 3548 | 3 | 1 | 3 | 599 |
| thinking: A vs C0 | combined | seconds per correct | thinking/A | thinking/C0 | 45.81 | 24.84 | 20.97 | -31.38 | 33.43 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | humaneval | pass@1 | thinking/B | thinking/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| thinking: B vs C0 | humaneval | tokens per correct | thinking/B | thinking/C0 | 8576 | 2851 | 5725 | -2535 | 7974 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | humaneval | generated tokens per correct | thinking/B | thinking/C0 | 7536 | 2662 | 4874 | -2666 | 7099 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | humaneval | seconds per correct | thinking/B | thinking/C0 | 70.38 | 24.84 | 45.54 | -24.68 | 65.77 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | mbpp | pass@1 | thinking/B | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: B vs C0 | mbpp | tokens per correct | thinking/B | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: B vs C0 | mbpp | generated tokens per correct | thinking/B | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: B vs C0 | mbpp | seconds per correct | thinking/B | thinking/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: B vs C0 | combined | pass@1 | thinking/B | thinking/C0 | 0.3333 | 1 | -0.6667 | -1 | 0 | 3 | 1 | 3 | 0 |
| thinking: B vs C0 | combined | tokens per correct | thinking/B | thinking/C0 | 8576 | 2851 | 5725 | -2535 | 7974 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | combined | generated tokens per correct | thinking/B | thinking/C0 | 7536 | 2662 | 4874 | -2666 | 7099 | 3 | 1 | 3 | 599 |
| thinking: B vs C0 | combined | seconds per correct | thinking/B | thinking/C0 | 70.38 | 24.84 | 45.54 | -24.68 | 65.77 | 3 | 1 | 3 | 599 |
| thinking: A_oracle vs B_oracle | humaneval | pass@1 | thinking/A_oracle | thinking/B_oracle | 0 | 0.6667 | -0.6667 | -1 | 0 | 3 | 0 | 2 | 0 |
| thinking: A_oracle vs B_oracle | humaneval | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 2991 | nan | nan | nan | 3 | 0 | 2 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 2754 | nan | nan | nan | 3 | 0 | 2 | 2000 |
| thinking: A_oracle vs B_oracle | humaneval | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | 26.19 | nan | nan | nan | 3 | 0 | 2 | 2000 |
| thinking: A_oracle vs B_oracle | mbpp | pass@1 | thinking/A_oracle | thinking/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A_oracle vs B_oracle | mbpp | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A_oracle vs B_oracle | mbpp | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A_oracle vs B_oracle | mbpp | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| thinking: A_oracle vs B_oracle | combined | pass@1 | thinking/A_oracle | thinking/B_oracle | 0 | 0.6667 | -0.6667 | -1 | 0 | 3 | 0 | 2 | 0 |
| thinking: A_oracle vs B_oracle | combined | tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 2991 | nan | nan | nan | 3 | 0 | 2 | 2000 |
| thinking: A_oracle vs B_oracle | combined | generated tokens per correct | thinking/A_oracle | thinking/B_oracle | nan | 2754 | nan | nan | nan | 3 | 0 | 2 | 2000 |
| thinking: A_oracle vs B_oracle | combined | seconds per correct | thinking/A_oracle | thinking/B_oracle | nan | 26.19 | nan | nan | nan | 3 | 0 | 2 | 2000 |

## RQ3: thinking and few-shot against baseline

Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).

| comparison | subset | metric | x | y | x value | y value | difference (x - y) | CI low | CI high | tasks | x solved per run | y solved per run | draws skipped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0: few-shot vs baseline | humaneval | pass@1 | few-shot/C0 | baseline/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | humaneval | tokens per correct | few-shot/C0 | baseline/C0 | 758.7 | 350 | 408.7 | 375 | 433 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/C0 | baseline/C0 | 58.33 | 157.7 | -99.33 | -133 | -75 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | humaneval | seconds per correct | few-shot/C0 | baseline/C0 | 1.33 | 2.073 | -0.7427 | -1.03 | -0.5383 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | mbpp | pass@1 | few-shot/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: few-shot vs baseline | mbpp | tokens per correct | few-shot/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: few-shot vs baseline | mbpp | seconds per correct | few-shot/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: few-shot vs baseline | combined | pass@1 | few-shot/C0 | baseline/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | combined | tokens per correct | few-shot/C0 | baseline/C0 | 758.7 | 350 | 408.7 | 375 | 433 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | combined | generated tokens per correct | few-shot/C0 | baseline/C0 | 58.33 | 157.7 | -99.33 | -133 | -75 | 3 | 3 | 3 | 0 |
| C0: few-shot vs baseline | combined | seconds per correct | few-shot/C0 | baseline/C0 | 1.33 | 2.073 | -0.7427 | -1.03 | -0.5383 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | humaneval | pass@1 | thinking/C0 | baseline/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | humaneval | tokens per correct | thinking/C0 | baseline/C0 | 2851 | 350 | 2501 | 1226 | 4257 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | humaneval | generated tokens per correct | thinking/C0 | baseline/C0 | 2662 | 157.7 | 2505 | 1230 | 4261 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | humaneval | seconds per correct | thinking/C0 | baseline/C0 | 24.84 | 2.073 | 22.77 | 10.95 | 39.16 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | mbpp | pass@1 | thinking/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: thinking vs baseline | mbpp | tokens per correct | thinking/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: thinking vs baseline | mbpp | generated tokens per correct | thinking/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: thinking vs baseline | mbpp | seconds per correct | thinking/C0 | baseline/C0 | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| C0: thinking vs baseline | combined | pass@1 | thinking/C0 | baseline/C0 | 1 | 1 | 0 | 0 | 0 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | combined | tokens per correct | thinking/C0 | baseline/C0 | 2851 | 350 | 2501 | 1226 | 4257 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | combined | generated tokens per correct | thinking/C0 | baseline/C0 | 2662 | 157.7 | 2505 | 1230 | 4261 | 3 | 3 | 3 | 0 |
| C0: thinking vs baseline | combined | seconds per correct | thinking/C0 | baseline/C0 | 24.84 | 2.073 | 22.77 | 10.95 | 39.16 | 3 | 3 | 3 | 0 |
| A: few-shot vs baseline | humaneval | pass@1 | few-shot/A | baseline/A | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| A: few-shot vs baseline | humaneval | tokens per correct | few-shot/A | baseline/A | 2116 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/A | baseline/A | 153 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: few-shot vs baseline | humaneval | seconds per correct | few-shot/A | baseline/A | 5.02 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: few-shot vs baseline | mbpp | pass@1 | few-shot/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: few-shot vs baseline | mbpp | tokens per correct | few-shot/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: few-shot vs baseline | mbpp | seconds per correct | few-shot/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: few-shot vs baseline | combined | pass@1 | few-shot/A | baseline/A | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| A: few-shot vs baseline | combined | tokens per correct | few-shot/A | baseline/A | 2116 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: few-shot vs baseline | combined | generated tokens per correct | few-shot/A | baseline/A | 153 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: few-shot vs baseline | combined | seconds per correct | few-shot/A | baseline/A | 5.02 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | pass@1 | thinking/A | baseline/A | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| A: thinking vs baseline | humaneval | tokens per correct | thinking/A | baseline/A | 5340 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | generated tokens per correct | thinking/A | baseline/A | 4793 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | humaneval | seconds per correct | thinking/A | baseline/A | 45.81 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | mbpp | pass@1 | thinking/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: thinking vs baseline | mbpp | tokens per correct | thinking/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: thinking vs baseline | mbpp | generated tokens per correct | thinking/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: thinking vs baseline | mbpp | seconds per correct | thinking/A | baseline/A | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| A: thinking vs baseline | combined | pass@1 | thinking/A | baseline/A | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| A: thinking vs baseline | combined | tokens per correct | thinking/A | baseline/A | 5340 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | combined | generated tokens per correct | thinking/A | baseline/A | 4793 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| A: thinking vs baseline | combined | seconds per correct | thinking/A | baseline/A | 45.81 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: few-shot vs baseline | humaneval | pass@1 | few-shot/B | baseline/B | 1 | 0 | 1 | 1 | 1 | 3 | 3 | 0 | 0 |
| B: few-shot vs baseline | humaneval | tokens per correct | few-shot/B | baseline/B | 1496 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B | baseline/B | 112.7 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: few-shot vs baseline | humaneval | seconds per correct | few-shot/B | baseline/B | 2.367 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: few-shot vs baseline | mbpp | pass@1 | few-shot/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: few-shot vs baseline | mbpp | tokens per correct | few-shot/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: few-shot vs baseline | mbpp | seconds per correct | few-shot/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: few-shot vs baseline | combined | pass@1 | few-shot/B | baseline/B | 1 | 0 | 1 | 1 | 1 | 3 | 3 | 0 | 0 |
| B: few-shot vs baseline | combined | tokens per correct | few-shot/B | baseline/B | 1496 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: few-shot vs baseline | combined | generated tokens per correct | few-shot/B | baseline/B | 112.7 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: few-shot vs baseline | combined | seconds per correct | few-shot/B | baseline/B | 2.367 | nan | nan | nan | nan | 3 | 3 | 0 | 2000 |
| B: thinking vs baseline | humaneval | pass@1 | thinking/B | baseline/B | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| B: thinking vs baseline | humaneval | tokens per correct | thinking/B | baseline/B | 8576 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: thinking vs baseline | humaneval | generated tokens per correct | thinking/B | baseline/B | 7536 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: thinking vs baseline | humaneval | seconds per correct | thinking/B | baseline/B | 70.38 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: thinking vs baseline | mbpp | pass@1 | thinking/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: thinking vs baseline | mbpp | tokens per correct | thinking/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: thinking vs baseline | mbpp | generated tokens per correct | thinking/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: thinking vs baseline | mbpp | seconds per correct | thinking/B | baseline/B | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B: thinking vs baseline | combined | pass@1 | thinking/B | baseline/B | 0.3333 | 0 | 0.3333 | 0 | 1 | 3 | 1 | 0 | 0 |
| B: thinking vs baseline | combined | tokens per correct | thinking/B | baseline/B | 8576 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: thinking vs baseline | combined | generated tokens per correct | thinking/B | baseline/B | 7536 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B: thinking vs baseline | combined | seconds per correct | thinking/B | baseline/B | 70.38 | nan | nan | nan | nan | 3 | 1 | 0 | 2000 |
| B_oracle: few-shot vs baseline | humaneval | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.3333 | 0.3333 | 0 | -1 | 1 | 3 | 1 | 1 | 0 |
| B_oracle: few-shot vs baseline | humaneval | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 2346 | 656 | 1690 | 546.5 | 1974 | 3 | 1 | 1 | 1098 |
| B_oracle: few-shot vs baseline | humaneval | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 168 | 170 | -2 | -64.5 | 64.5 | 3 | 1 | 1 | 1098 |
| B_oracle: few-shot vs baseline | humaneval | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 5.084 | 4.405 | 0.6792 | -1.647 | 2.583 | 3 | 1 | 1 | 1098 |
| B_oracle: few-shot vs baseline | mbpp | pass@1 | few-shot/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: few-shot vs baseline | mbpp | tokens per correct | few-shot/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: few-shot vs baseline | mbpp | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: few-shot vs baseline | mbpp | seconds per correct | few-shot/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: few-shot vs baseline | combined | pass@1 | few-shot/B_oracle | baseline/B_oracle | 0.3333 | 0.3333 | 0 | -1 | 1 | 3 | 1 | 1 | 0 |
| B_oracle: few-shot vs baseline | combined | tokens per correct | few-shot/B_oracle | baseline/B_oracle | 2346 | 656 | 1690 | 546.5 | 1974 | 3 | 1 | 1 | 1098 |
| B_oracle: few-shot vs baseline | combined | generated tokens per correct | few-shot/B_oracle | baseline/B_oracle | 168 | 170 | -2 | -64.5 | 64.5 | 3 | 1 | 1 | 1098 |
| B_oracle: few-shot vs baseline | combined | seconds per correct | few-shot/B_oracle | baseline/B_oracle | 5.084 | 4.405 | 0.6792 | -1.647 | 2.583 | 3 | 1 | 1 | 1098 |
| B_oracle: thinking vs baseline | humaneval | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6667 | 0.3333 | 0.3333 | 0 | 1 | 3 | 2 | 1 | 0 |
| B_oracle: thinking vs baseline | humaneval | tokens per correct | thinking/B_oracle | baseline/B_oracle | 2991 | 656 | 2335 | 746.3 | 7191 | 3 | 2 | 1 | 599 |
| B_oracle: thinking vs baseline | humaneval | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 2754 | 170 | 2584 | 1064 | 7203 | 3 | 2 | 1 | 599 |
| B_oracle: thinking vs baseline | humaneval | seconds per correct | thinking/B_oracle | baseline/B_oracle | 26.19 | 4.405 | 21.79 | 7.661 | 64.79 | 3 | 2 | 1 | 599 |
| B_oracle: thinking vs baseline | mbpp | pass@1 | thinking/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: thinking vs baseline | mbpp | tokens per correct | thinking/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: thinking vs baseline | mbpp | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: thinking vs baseline | mbpp | seconds per correct | thinking/B_oracle | baseline/B_oracle | nan | nan | nan | nan | nan | 0 |  |  | 0 |
| B_oracle: thinking vs baseline | combined | pass@1 | thinking/B_oracle | baseline/B_oracle | 0.6667 | 0.3333 | 0.3333 | 0 | 1 | 3 | 2 | 1 | 0 |
| B_oracle: thinking vs baseline | combined | tokens per correct | thinking/B_oracle | baseline/B_oracle | 2991 | 656 | 2335 | 746.3 | 7191 | 3 | 2 | 1 | 599 |
| B_oracle: thinking vs baseline | combined | generated tokens per correct | thinking/B_oracle | baseline/B_oracle | 2754 | 170 | 2584 | 1064 | 7203 | 3 | 2 | 1 | 599 |
| B_oracle: thinking vs baseline | combined | seconds per correct | thinking/B_oracle | baseline/B_oracle | 26.19 | 4.405 | 21.79 | 7.661 | 64.79 | 3 | 2 | 1 | 599 |
| A_oracle: configuration-independent | combined | pass@1 | baseline, few-shot, thinking |  | 0 |  | 0 |  |  | 3 | 0 |  |  |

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
| 2048 | baseline | C0 | 1 | 3 | 350 | 157.7 | 2.073 | 0 |
| 2048 | baseline | A | 0 | 0 |  |  |  | 0 |
| 2048 | baseline | B | 0 | 0 |  |  |  | 0 |
| 2048 | baseline | A_oracle | 0 | 0 |  |  |  | 0 |
| 2048 | baseline | B_oracle | 0.3333 | 1 | 656 | 170 | 4.405 | 0 |
| 2048 | few-shot | C0 | 1 | 3 | 758.7 | 58.33 | 1.33 | 0 |
| 2048 | few-shot | A | 0.3333 | 1 | 2116 | 153 | 5.02 | 0 |
| 2048 | few-shot | B | 1 | 3 | 1496 | 112.7 | 2.367 | 0 |
| 2048 | few-shot | A_oracle | 0 | 0 |  |  |  | 0 |
| 2048 | few-shot | B_oracle | 0.3333 | 1 | 2346 | 168 | 5.084 | 0 |
| 2048 | thinking | C0 | 0.3333 | 1 | 6083 | 5518 | 50.6 | 0.6667 |
| 2048 | thinking | A | 0.3333 | 1 | 4616 | 4069 | 38.73 | 0.3333 |
| 2048 | thinking | B | 0.3333 | 1 | 6261 | 5422 | 50.47 | 0.2 |
| 2048 | thinking | A_oracle | 0 | 0 |  |  |  | 0 |
| 2048 | thinking | B_oracle | 0.6667 | 2 | 2653 | 2416 | 22.89 | 0.3333 |
| 4096 | baseline | C0 | 1 | 3 | 350 | 157.7 | 2.073 | 0 |
| 4096 | baseline | A | 0 | 0 |  |  |  | 0 |
| 4096 | baseline | B | 0 | 0 |  |  |  | 0 |
| 4096 | baseline | A_oracle | 0 | 0 |  |  |  | 0 |
| 4096 | baseline | B_oracle | 0.3333 | 1 | 656 | 170 | 4.405 | 0 |
| 4096 | few-shot | C0 | 1 | 3 | 758.7 | 58.33 | 1.33 | 0 |
| 4096 | few-shot | A | 0.3333 | 1 | 2116 | 153 | 5.02 | 0 |
| 4096 | few-shot | B | 1 | 3 | 1496 | 112.7 | 2.367 | 0 |
| 4096 | few-shot | A_oracle | 0 | 0 |  |  |  | 0 |
| 4096 | few-shot | B_oracle | 0.3333 | 1 | 2346 | 168 | 5.084 | 0 |
| 4096 | thinking | C0 | 0.6667 | 2 | 4142 | 3860 | 35.72 | 0.3333 |
| 4096 | thinking | A | 0.3333 | 1 | 5340 | 4793 | 45.81 | 0 |
| 4096 | thinking | B | 0.3333 | 1 | 8576 | 7536 | 70.38 | 0 |
| 4096 | thinking | A_oracle | 0 | 0 |  |  |  | 0 |
| 4096 | thinking | B_oracle | 0.6667 | 2 | 2991 | 2754 | 26.19 | 0 |
| 8192 | baseline | C0 | 1 | 3 | 350 | 157.7 | 2.073 | 0 |
| 8192 | baseline | A | 0 | 0 |  |  |  | 0 |
| 8192 | baseline | B | 0 | 0 |  |  |  | 0 |
| 8192 | baseline | A_oracle | 0 | 0 |  |  |  | 0 |
| 8192 | baseline | B_oracle | 0.3333 | 1 | 656 | 170 | 4.405 | 0 |
| 8192 | few-shot | C0 | 1 | 3 | 758.7 | 58.33 | 1.33 | 0 |
| 8192 | few-shot | A | 0.3333 | 1 | 2116 | 153 | 5.02 | 0 |
| 8192 | few-shot | B | 1 | 3 | 1496 | 112.7 | 2.367 | 0 |
| 8192 | few-shot | A_oracle | 0 | 0 |  |  |  | 0 |
| 8192 | few-shot | B_oracle | 0.3333 | 1 | 2346 | 168 | 5.084 | 0 |
| 8192 | thinking | C0 | 1 | 3 | 2851 | 2662 | 24.84 | 0 |
| 8192 | thinking | A | 0.3333 | 1 | 5340 | 4793 | 45.81 | 0 |
| 8192 | thinking | B | 0.3333 | 1 | 8576 | 7536 | 70.38 | 0 |
| 8192 | thinking | A_oracle | 0 | 0 |  |  |  | 0 |
| 8192 | thinking | B_oracle | 0.6667 | 2 | 2991 | 2754 | 26.19 | 0 |
