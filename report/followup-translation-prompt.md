# Follow-up experiment: a clarified translation prompt

Status: proposed 2026-11-14, not run. It builds on the main run (`results/main`, `report/rq-findings.md`) and is written before any follow-up data exists, so its predictions count as prior. Main-run numbers were updated on 2026-11-30 after the file-size-limit fix (`report/notes.md`, "Harness error: file size limit").

## Why

Reading the held-out traces showed that thinking translation calls get stuck on questions the prompt leaves open: whether the Python is buggy, whether the given C++ signature is right, and which return type to use. The numbers support that:

* **Translation reasons more than writing.** A thinking B call spends 2,328 reasoning tokens on average (median 1,867) to translate Python it was handed. That's more than the 2,086 (median 1,374) the stage-1 call spends writing that Python, and close to C0's 2,742 for writing C++ from scratch. B-oracle, translating known-correct Python, spends 2,515.
* **The deliberation is specific to translation.** These are keyword counts over all three runs' thinking traces. They are a rough proxy and haven't been validated.

  | Call | "signature" 5+ times | "return type" 3+ times | Says the Python has a bug |
  | :--- | :--- | :--- | :--- |
  | C0 | 6% | 3% | — |
  | Stage 1 | 3% | 6% | — |
  | B | 45% | 17% | 4% |
  | B-oracle | 40% | 18% | 9% |

Sampled sentences show three sources:

1. **Output format.** The model rereads "return the complete C++ function (signature and body)" and checks its compliance.
2. **Type mapping.** It notices that Python says `int` while the signature says `long` (and likewise `Union` vs `std::variant`, `float` vs `double`), then asks whether the signature is a mistake.
3. **Faithful vs correct.** "Behave exactly like the Python" leaves open whether to keep apparent bugs, and what to return where the Python raises an error (for example `min` of an empty list with a `long` return type). B-oracle raises this on reference Python that is correct.

A fourth gap is not deliberation but a missing line. C0's prompt is MultiPL-E's, which starts with `#include<bits/stdc++.h>`. The translation prompt gives only the signature, and assembly puts the harness's includes after the generated code, so they can't rescue it. Compile failures whose log names a missing standard header (`std::vector` not declared, and so on) make up 33% of all baseline B and B-oracle attempts, 18–20% under thinking, about 1% under few-shot (the examples carry `#include` lines) and under 1% for C0.

Translation is where the detour loses: B's C++ fails on 17–54% of attempts whose stage-1 Python passed (`rq-findings.md`, RQ2). If much of the translation call's reasoning goes to questions a prompt could answer, the main run overstates B's unavoidable cost.

## Question

**How much of the translation call's cost comes from ambiguity in its prompt, and does removing that ambiguity change how often a correct Python solution survives translation?**

* **Expected:** headers alone raise B and B-oracle's pass@1, most at baseline, and leave reasoning unchanged. On top of headers, the clarified prompt cuts reasoning tokens per thinking translation call by at least a fifth. It lowers the share of passing stage-1 Python that is lost in translation, and it raises B-oracle's pass@1. B's tokens per correct falls, but stays above C0's.
* **Surprising:** reasoning per call doesn't fall, which would mean the deliberation is a habit of thinking mode rather than a response to the prompt. A second surprise would be reasoning that falls while pass@1 drops, meaning the deliberation was doing useful checking.

## Design

**One change: the translation prompt.**
* Everything else stays fixed: the model file, llama.cpp build, sampling settings, cap, sandbox, compiler flags, tasks and harnesses.
* **B reuses the main run's stage-1 Python.** Each follow-up B call translates the same extracted code as main-run B for that task, configuration and run. So the comparison is paired at the attempt level, and stage-1 cost is identical by construction.
* B-oracle uses the same reference Python as before.

**The clarified prompt** keeps the current wording's intent and adds five parts:

1. **Output rule.** "Output only the function definition, with exactly this signature," stated once. This replaces "(signature and body)".
2. **Type map.** A short fixed table of the MultiPL-E conventions the signatures follow:
   * `int`→`long`, `float`→`float`, `str`→`std::string`, `bool`→`bool`
   * `List[T]`→`std::vector<T>`, `Tuple[...]`→`std::tuple<...>`, `Dict[K, V]`→`std::map<K, V>`
   * `Union`→`std::variant`

   The prompt also says the mapping is intentional and the signature is correct.
3. **Faithfulness.**
   * B: "Reproduce the Python's behaviour, including any behaviour that looks wrong."
   * B-oracle: "This Python is known to be correct."
4. **Error policy.** "Where the Python raises an exception, throw `std::invalid_argument`. Inputs that make the Python raise are not tested."
5. **Headers.** The translation prompt opens its C++ block with the same `#include<bits/stdc++.h>` line C0's prompt carries, so both pipelines get the same headers.

Part 5 fixes a failure, not a deliberation, and it will likely move pass@1 more than the other four together. So the primary run also includes a **headers-only** prompt (the main prompt plus part 5) beside the full one. The difference between them is what the four deliberation parts do.

A pilot on the main run's 60-task pilot sample checks the prompt before the full run (see open item 1). After the pilot, the prompt is frozen and stored as `prompts/translate_py_cpp_clarified.txt`.

**Prompt files** (written 2026-11-14, not yet used by any run):
* `prompts/translate_py_cpp_headers.txt`: the frozen translation prompt plus C0's two `#include` lines above the signature, nothing else (a test holds it to that). It keeps C0's output rule, "the complete C++ function (signature and body)", on purpose. C0's prompt has the same rule and never mentions headers, yet C0 misses a header in at most 0.8% of attempts, because the `#include` lines sit in the code block it completes and the model copies them. Adding "and the #include lines" would be a second change and make the prompt differ from C0's. The clarified prompt does say it, since it changes several things at once.
* `prompts/translate_py_cpp_clarified.txt` (B) and `prompts/translate_py_cpp_clarified_oracle.txt` (B-oracle): all five parts. They differ only in the faithfulness line, so B-oracle needs its own template key; today B and B-oracle share `translate_py_cpp`.

**Estimated cost of a headers-only rerun** (B and B-oracle, 3 configurations × 3 runs, 512 tasks, 9,216 calls), from the main run's own records:
* Generation: 22.1 GPU-hours in the main run (thinking 19.4, few-shot 1.5, baseline 1.2). The header adds a dozen or so prompt tokens, which barely changes prefill time. If the model copies the lines into its answer as C0 does, that adds about the same number of output tokens per call, roughly 20 minutes over all calls. Thinking reasoning could shift either way; ±10% is about ±2 hours.
* Evaluation: B and B-oracle took 3.2 hours with one sandbox; more programs will now compile and run their tests, so about 3.5 hours.
* Total: about 25–26 hours, or about 8.5 hours per run. Thinking alone is about 21 hours; baseline and few-shot together about 5.
* Not built yet: a run mode that takes B's input from the main run's stage-1 code and tags the calls by prompt version. Without it, a full run would also regenerate C0 and stage 1 (another 21.8 GPU-hours) and B would translate different Python.

**Conditions and configurations.**
* **Primary:** B and B-oracle with the headers-only and the clarified prompt under thinking, three runs, 512 tasks. One prompt's B and B-oracle calls took about 19 GPU-hours in the main run (B 9.3 h, B-oracle 10.1 h), so the two prompts take about 39. Evaluation adds its own time.
* **Secondary:** the same under baseline and few-shot, about 2.7 GPU-hours for both. These show whether the parts help without reasoning, where there is no deliberation to remove.
* A is untouched: py2many doesn't read the prompt.

**Attribution (optional).** Which part matters most? Run four leave-one-out prompts, each dropping one part, under thinking, one run, on a 128-task random sample (seed 680). That's about 1.6 GPU-hours per prompt for B and B-oracle together, so about 6.5 hours in all.

## Measures

All comparisons are follow-up minus main run, over the same tasks and runs, with the study's paired bootstrap (2000 draws, seed 680).

* **Primary:**
  * headers-only against the main run, then clarified against headers-only;
  * reasoning tokens per translation call;
  * pass@1 for B and B-oracle;
  * tokens and seconds per correct for B as a whole pipeline (stage 1 + translation).
* **Mechanism:**
  * The loss rate: the share of attempts with passing stage-1 Python whose C++ fails. Main run: 54% baseline, 17% few-shot, 27% thinking.
  * The silent-repair rate. The faithfulness line is expected to push it toward zero. It was already 2–4%, so B gives up little.
  * Failure step (compile vs test) for the lost attempts.
* **Deliberation:**
  * the keyword rates above, as a quick check;
  * as the reported measure, a hand-labelled sample of 50 thinking traces from each prompt, marking passages that deliberate over format, types, faithfulness or errors, with their token span. This follows the Python-draft detector's held-out procedure: the labeling guide is written first, labels are blind to the prompt version, and they are scored once.
* **Token accounting:** the clarified prompt adds roughly 150 input tokens per call. They are counted in the totals, as the few-shot examples are.

## Threats

* **Post-hoc motivation.** The idea came from reading main-run traces, so this is exploratory. The report presents it as a follow-up, not as part of the pre-registered RQs.
* **Different sampling draws.** Each run is a new sample, and the paired bootstrap carries run-to-run variance. The main run's three runs showed small variation (pilot-02), so a real effect of a fifth should be clear of it.
* **The type map can cause its own deliberation.** For example, the model may check every row of the table. The labelled sample shows whether that happens.
* **A clarified prompt helps B and C0 differently.** C0's prompt could be clarified too (output rule, error policy). Not doing so is a choice, and the report states it: the question is about the translation call. A C0-clarified run (about 11 GPU-hours under thinking) would settle the question if needed.
* **Hardware state.** The RTX 3080 also drives a display. Seconds are compared under the same session checks as the main run.

## What this follow-up doesn't do

* Change stage 1. Showing stage 1 the C++ signature, or having it annotate in C++-compatible types, would also cut type deliberation, but it changes A and B's shared input. It is a separate experiment.
* Pre-fill the signature in the assistant turn. With thinking on, Qwen3's reasoning comes first in the assistant turn, so a pre-filled signature would land before the think block. It is left out unless the pilot shows a clean way to do it.
* Re-run the "think once" or signature-removal variants from the design doc's §13. They are still optional.

## What would change in the repo

* `prompts/translate_py_cpp_clarified.txt`, with an entry in `configs/experiment.yaml` under a new follow-up run config, so the main run's frozen config stays untouched.
* A run mode that takes the main run's stage-1 code as B's input instead of generating it. The calls are tagged by prompt version, and the main run's `calls.jsonl` is never written to.
* Analysis: a comparison table of follow-up vs main run per condition, configuration and subset, plus the loss-rate and deliberation tables. It follows the existing `analysis/components/tables.py` pattern.
* `runs/followup-clarified/run-{1,2,3}` and `results/followup-clarified/`.

## A cheaper first check

The header effect can be bounded without generating anything. Re-evaluate the main run's B and B-oracle C++ with `#include<bits/stdc++.h>` placed before it, counting only the attempts that failed on a missing header. It is an evaluation-only sensitivity check, reported apart from the frozen scoring track. It shows how many of those attempts would pass and so how much of B's loss is headers, before any GPU time is spent.

**Done (2026-11-14), `results/header-fix`, `report/notes.md`.** With the header, thinking B's pass@1 goes from 0.631 to 0.798 and B-oracle's from 0.711 to 0.904, and B ties C0 on pass@1 in few-shot and thinking. B's loss of correct stage-1 Python falls from 54/17/27% to 16/12/7%. So headers explain most of the loss. What remains for the four deliberation parts is mainly cost: thinking B still spends 2,435 more tokens per correct than C0. (Numbers as updated 2026-11-30, after the file-size-limit fix.)

## Pilot cost (estimated 2026-11-21)

The pilot is one run of the main run's 60 pilot tasks (`configs/pilot.yaml`: stratified by dataset, seed 680; all 60 are in the 512-task set), B and B-oracle, under thinking. B translates main-run run 1's stage-1 Python for those tasks. The estimate uses the main run's own times for the same 60 tasks, per run:

| Configuration | B calls | B-oracle calls | Evaluation (B and B-oracle) |
| :--- | :--- | :--- | :--- |
| thinking | 21.7 min | 22.7 min | 1.8 min |
| few-shot | 1.2 min | 3.1 min | 1.6 min |
| baseline | 0.9 min | 2.9 min | 1.7 min |

* **Headers-only prompt, thinking:** about 44 minutes of generation and 2 of evaluation, about 50 minutes with server start-up.
* **Clarified prompt, thinking:** about the same, or less if it cuts reasoning as predicted. Both prompts together: about 1.5 hours.
* **Baseline and few-shot:** about 10 minutes more per prompt. They are cheap and also check extraction without thinking.
* **Uncertainty:** thinking reasoning length. A 10% shift moves each prompt's estimate by about 5 minutes.
* **Prerequisite:** the run mode that takes B's input from the main run's stage-1 code and tags calls by prompt version (see "What would change in the repo"). The pilot needs it as much as the full run does.

## Open items

1. **Pilot acceptance.** On the 60 pilot tasks under thinking, the clarified prompt must keep extraction failures at or below the main run's rate. If it doesn't, the output rule is reworded before the full run.
2. **Sample size for the labelled deliberation set.** 50 per prompt is taken from the detector's held-out set. A power check on the pilot traces may change it.
