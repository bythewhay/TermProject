# Results against the RQ predictions

Main run, three runs, 512 tasks, combined subset unless noted. Differences carry the paired bootstrap 95% CI from `results/main` (x − y). "Per correct" means a run's whole cost, failed attempts included, divided by its solved tasks, averaged over runs. "Tokens of a correct attempt" is the mean over solved attempts alone, which is what one success costs when it happens. The predictions are the proposal's (§Research questions). Where the design doc's §2 words them differently, that's noted.

## RQ1: Is writing Python cheaper than writing C++?

**Expected:** Python is cheaper, mostly in reasoning, and part of the C++ reasoning goes to drafting Python. **Surprising:** the same reasoning, and only the output differs.

**Verdict: Python is cheaper, mostly in reasoning, as expected. The Python-drafting part isn't supported.**

| Configuration | C0 vs stage 1, generated tokens per call | Tokens per correct | Seconds per correct |
| :--- | :--- | :--- | :--- |
| baseline | 177 vs 119 (+58 [42, 82]) | 510 vs 373 (+137 [100, 187]) | 2.26 vs 1.35 |
| few-shot | 126 vs 71 (+55 [41, 79]) | 1901 vs 1437 (+463 [370, 568]) | 2.03 vs 1.13 |
| thinking | 2883 vs 2190 (+693 [566, 822]) | 3869 vs 2746 (+1122 [903, 1363]) | 33.0 vs 22.9 |

* **Reasoning vs output (thinking):** C0 uses 2,742 reasoning and 141 output tokens per call, and stage 1 uses 2,086 and 104. Both are about 1.3× larger for C++, but reasoning is 95% of the tokens, so 95% of the absolute difference is reasoning. The surprising outcome (only the output differs) is ruled out.
* **Python drafts in C0 reasoning:** the detector flags 20 of 1,536 C0 thinking traces (1.3%), and in the held-out set only 1 of 5 flagged C0 traces was a real draft. The flagged regions hold 0.02% of C0 reasoning tokens. Recall is unmeasured, so some drafts may be missed, but there's no sign that a meaningful share of C++ reasoning goes to Python. Your labeling note fits this: the drafting you saw came where the C0 prompt mentioned Python (MBPP's w3resource links).
* **Pass rate:** stage-1 Python passes more often than C0's C++ in every configuration (thinking: 0.858 vs 0.790, −0.068 [−0.091, −0.048]). But these are different test suites in different languages, so it isn't a like-for-like accuracy comparison.

## RQ2: Does the Python detour reach correct C++ more cheaply?

**Expected:** transpiled (A) is cheaper per call but fails often enough that its cost per correct is worse than direct (C0). LLM-translated (B) costs more but gains accuracy by partly re-solving the task. **Surprising:** B cheaper per correct than direct generation *or transpilation*. The design doc's version drops "or transpilation".

**Verdict: the cost predictions hold. The accuracy mechanism for B does not. The proposal's surprise is half met: B beats A in seconds per correct in every configuration, and in tokens per correct with few-shot and thinking.**

| Configuration | pass@1, C0 / A / B | Tokens per correct, C0 / A / B | Tokens of a correct attempt, C0 / A / B | Seconds per correct, C0 / A / B |
| :--- | :--- | :--- | :--- | :--- |
| baseline | 0.69 / 0.13 / 0.34 | 510 / 2,186 / 1,840 | 328 / 249 / 584 | 3.3 / 14.3 / 10.5 |
| few-shot | 0.68 / 0.15 / 0.62 | 1,901 / 7,334 / 3,613 | 1,268 / 1,042 / 2,190 | 3.1 / 11.9 / 5.7 |
| thinking | 0.79 / 0.15 / 0.62 | 3,869 / 16,240 / 8,090 | 2,677 / 2,016 / 4,763 | 33.9 / 141.2 / 69.1 |

* **Why A costs the most per correct although py2many spends no tokens:** every A token is the stage-1 Python call. A correct A attempt is the cheapest of the three (249 tokens at baseline against C0's 328), but A converts only 13–15% of attempts into passing C++, so each success also carries the tokens of the 85% that failed. The column is selective, though: each condition's correct attempts are the tasks it can solve, and A solves mostly easy ones. Use it as context, not as a comparison between conditions.
* **A (py2many):** cheaper per call (one stage-1 call, zero translation tokens), but pass@1 is 0.53–0.64 below C0 (all CIs exclude 0). That makes it 3.9–4.3× C0's tokens per correct. Translation is the bottleneck: py2many accepts only 69% of inputs, and of baseline stage-1 Python that passes its tests, only 204 of 1,194 attempts (17%) end as passing C++. Even on correct reference Python (A-oracle), it reaches only 0.195.
* **B costs more than C0, as expected:** 1.9–3.6× the tokens per correct, and 1.8–3.2× the seconds.
* **But B doesn't gain accuracy:** B stays below C0 in every configuration. The gap is smallest with few-shot (−0.057 [−0.091, −0.020]). Re-solving is rare. Silent repair rescues only 2.0%, 4.3% and 1.9% of tasks whose stage-1 Python failed, and B traces rarely draft Python (1.6% flagged, held-out precision 0.75). What actually happens is that translation *loses* correct Python: of attempts whose stage-1 Python passed, B's C++ failed on 56% (baseline), 18% (few-shot) and 29% (thinking).
* **Much of that loss is missing headers, not translation.** C0's prompt is MultiPL-E's, which starts with `#include<bits/stdc++.h>`. The translation prompt gives only the target signature, and the harness's includes come after the generated code, so they can't help. Compile failures whose log names a missing standard header (mostly `std::vector` and `std::string`) are 32.8% of all baseline B attempts and 32.7% of B-oracle's, 17.8% and 19.5% under thinking, 0.8% and 1.5% under few-shot (the examples carry `#include` lines), and at most 0.8% for C0. This is the frozen scoring rule (no repairs), so the numbers stand, but B's deficit against C0 is partly a prompt asymmetry.
* **B vs A:** With few-shot and thinking, B needs about half of A's tokens and seconds per correct, and every interval excludes 0: tokens −3,721 [−5,580, −2,545] and −8,150 [−11,882, −5,512], seconds −6.3 [−9.3, −4.1] and −72 [−105, −49]. At baseline, B is cheaper in seconds (−3.8 [−7.6, −1.1]), but the token difference is not clear: −347 [−927, +69]. That's because A solves only about 68 tasks per run, so its cost per correct is noisy. B's pass@1 is higher than A's in every configuration (+0.21, +0.48, +0.47; all CIs exclude 0). Under the proposal's wording this is a surprise; under the design doc's it isn't.
* **Oracles (translation alone):** B-oracle beats A-oracle on pass@1 by 0.24, 0.56 and 0.47, the opposite of Pan et al.'s "transpiler can beat the LLM", here from a dynamically typed source. A-oracle is cheaper in seconds per correct than B-oracle at baseline (4.36 vs 5.69, CI [−2.78, −0.14]) and thinking (4.36 vs 36.9), and they tie with few-shot (4.36 vs 4.08, CI includes 0). For reference, B-oracle reaches 0.44 zero-shot and 0.75 with three examples, against GPT-3.5's 0.766 and 0.843 on MultiPL-C2C.
* **Not anticipated:** few-shot B-oracle (0.754) beats few-shot C0 (0.680). So translating *correct* Python into C++ is easier for the model than writing C++ itself. The detour fails because stage 1 is wrong 14–26% of the time and the translation loses some correct solutions, not because translating is hard.

## RQ3: Thinking vs few-shot examples

**Question (proposal):** does thinking cost less per correct than few-shot? **Expected:** thinking gives the highest pass@1 at several times the cost, and few-shot lands between thinking and zero-shot at a lower token cost. **Surprising:** thinking *or* few-shot doesn't raise pass@1 at all. The design doc's version reads "neither".

**Verdict: thinking costs far more per correct than few-shot in every condition (every interval excludes 0). Thinking gives the highest pass@1 only for direct C++. For translation, few-shot ties it (B) or beats it (B-oracle). The proposal's surprise is met for C0: few-shot doesn't raise its pass@1.**

| Condition | pass@1, baseline / few-shot / thinking | Tokens per correct | Tokens of a correct attempt | Seconds per correct |
| :--- | :--- | :--- | :--- | :--- |
| C0 | 0.691 / 0.680 / 0.790 | 510 / 1,901 / 3,869 | 328 / 1,268 / 2,677 | 3.3 / 3.1 / 33.9 |
| A | 0.133 / 0.146 / 0.145 | 2,186 / 7,334 / 16,240 | 249 / 1,042 / 2,016 | 14.3 / 11.9 / 141.2 |
| B | 0.344 / 0.624 / 0.615 | 1,840 / 3,613 / 8,090 | 584 / 2,190 / 4,763 | 10.5 / 5.7 / 69.1 |
| B-oracle | 0.437 / 0.754 / 0.670 | 757 / 1,606 / 4,205 | 293 / 1,139 / 2,863 | 5.7 / 4.1 / 36.9 |

* **C0:** thinking adds +0.098 [0.067, 0.128] pass@1 at 7.6× the tokens and 10× the seconds per correct. Few-shot changes pass@1 by −0.011 [−0.037, +0.014], so not at all. Its token cost is 3.7× baseline (the examples are input, counted in full), but its seconds per correct are slightly *lower* (−0.20 [−0.36, −0.04]), because prefill is fast and the answers get shorter.
* **Translation (B, B-oracle):** both settings raise pass@1 by +0.23 to +0.32 over baseline (all CIs exclude 0). Compared directly, thinking minus few-shot pass@1 is −0.008 [−0.055, +0.035] for B, a tie, and −0.084 [−0.126, −0.041] for B-oracle, where few-shot wins. Few-shot costs less than half the tokens and about a tenth of the seconds. Here few-shot doesn't land "between": it dominates thinking. But part of that is headers: the few-shot examples show `#include` lines, and thinking translations miss a header on 18–20% of attempts against 1–2% for few-shot. That's larger than B-oracle's 8.4-point gap, so without the header asymmetry thinking might lead.
* **Thinking vs few-shot, cost:** thinking costs more per correct in every condition. For C0 it's +1,968 [+1,702, +2,253] tokens and +30.8 [+28.0, +33.8] seconds, and for B it's +4,477 tokens and +63 seconds. For C0, thinking also beats few-shot on pass@1: +0.109 [+0.077, +0.142].
* **A:** neither setting moves pass@1 (CIs include 0), because py2many caps it. Thinking just multiplies A's cost by 7.4×.
* **"Several times the cost" holds everywhere:** thinking costs 4.4–7.6× baseline's tokens per correct and 6.5–10× its seconds.

## Holds without the 16 harness-defect tasks

Dropping them raises every pass@1 by about 0.004–0.026 and lowers costs per correct slightly. No conclusion above changes (`results/main/untestable.md`).

## Gaps to close before the report

1. **Python-draft rates need the held-out caveat:** C0's flagged rate overstates real drafts (precision 0.20 in the sample), and recall is unmeasured.
2. **Proposal vs design doc wording:** the RQ2 surprise ("or transpilation") and the RQ3 surprise ("or" vs "neither") differ, and they give different verdicts. The report should state the proposal's predictions, since they were the ones written before the run.
3. **Missing headers in translation (RQ2, RQ3):** state the asymmetry and its size. An evaluation-only re-check with the header added would bound it (`report/followup-translation-prompt.md`).
4. **RQ1 pass rates** compare C++ tests with Python tests. Present them as context, not as an accuracy comparison.
