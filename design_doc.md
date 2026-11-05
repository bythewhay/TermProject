# Technical Design Document: The Python Detour — Token and Time Costs of Reaching C++ Through Transpilers and LLMs

**Author:** Nicholas Whay  
**Target Class:** CSCI680: AI for Software Engineering  
**Instructor:** Prof. Antonio Mastropaolo  
**Date:** October 2026  
**Status:** Matches `proposal/proposal.tex` as of 22 Oct 2026. Where the two disagree, the proposal wins; record the disagreement in Section 13.

---

## 1. Executive Summary
Code generation with LLMs is paid for in tokens and time, and reasoning models multiply both. There is evidence that models are cheapest when they write Python, and that coding agents detour through Python on their own before writing other languages. This project measures what a *deliberate* detour costs: an LLM writes Python, and then either a rule-based transpiler (**py2many**, zero tokens) or a second LLM call translates it to C++. These pipelines are compared with generating C++ directly.

The primary measures are **tokens per correct solution** and **seconds per correct solution**, with every LLM call's tokens split into **input, reasoning, and output**. One model, **Qwen3-8B**, runs each pipeline in three configurations: thinking off, thinking off with few-shot examples, and thinking on. The study also tracks two behaviors: whether the model drafts Python inside its reasoning when asked for C++ ("spontaneous Python detours"), and whether an LLM translator silently fixes buggy Python instead of translating it faithfully ("silent repair").

---

## 2. Research Questions (RQs)

The expected and surprising outcomes are drafts and should be confirmed before the main run. They are written down now so the analysis is not fitted to the results.

* **RQ1 (Language):** Given the same task, does the model spend fewer tokens and less time writing Python than writing C++?
  * *Expected:* Python is cheaper, mostly in reasoning rather than in shorter final code, and part of the C++ reasoning goes to drafting Python.
  * *Surprising:* reasoning tokens are the same in both languages and only the output code differs.
* **RQ2 (Pipelines):** Counting every stage, does routing through Python reach a correct C++ solution for fewer tokens or less time than generating C++ directly?
  * *Expected:* the transpiled pipeline is cheaper per call but struggles with translation, so its cost per correct solution ends up worse than direct generation. The LLM-translated pipeline costs more, but its accuracy rises because it partly re-solves the task instead of translating it, which shows up as Python drafts and silent repairs of buggy Python.
  * *Surprising:* the LLM-translated pipeline is cheaper per correct solution than direct generation.
* **RQ3 (Thinking):** Does thinking mode raise pass@1 enough to justify its cost, compared with spending tokens on few-shot examples instead?
  * *Expected:* thinking gives the highest pass@1 at several times the cost per correct solution; few-shot lands between thinking and zero-shot at a lower token cost.
  * *Surprising:* neither thinking nor few-shot examples raises pass@1 at all.

---

## 3. Experimental Pipeline & System Architecture

```
                                                            [Benchmark Task]
                                                                    │
            ┌─────────────────────────────────┬─────────────────────┴─────────────────────┐
            ▼                                 ▼                                           ▼
 [1. Direct Generation]           [2. LLM Python Pipeline]                      [3. Oracle Pipeline]
     Model: Qwen3-8B                   Model: Qwen3-8B                            Dataset reference
      Prompt -> C++                   Prompt -> Python                             Python (no LLM)
            │                                 │                                           │
            │                                 ▼                                           ▼
            │                      [RightTyper Annotation]                     [RightTyper Annotation]
            │                                 │                                           │
            │                          ┌──────┴──────┐                             ┌──────┴──────┐
            │                          ▼             ▼                             ▼             ▼
            │                       py2many         LLM                         py2many         LLM
            │                      (Cond. A)     (Cond. B)                    (A-oracle)    (B-oracle)
            │                          │             │                             │             │
            ▼                          ▼             ▼                             ▼             ▼
     {C++ (Cond. 0)}                 {C++}         {C++}                         {C++}         {C++}
            │                          │             │                             │             │
            └──────────────────────────┴─────────────┴──────────────┬──────────────┴─────────────┘
                                                                    ▼
                                                      [Automated Evaluation Engine]
                                                  1. `g++ -std=c++17` compile
                                                  2. C++ unit tests (ASan + UBSan, timeout)
                                                  3. Python tests on stage-1 Python (branch 2 only)
                                                  4. Per-call token and per-stage timing logs
                                                  5. Python-draft detection on reasoning traces
```

Every LLM step (the two generation boxes and both LLM translators) runs in each of the three configurations in Section 4.3. A-oracle uses no LLM at all.

---

## 4. Methodology

### 4.1 Tasks
* **Source:** the 558 HumanEval and MBPP problems that **MultiPL-E** translates to C++ (161 HumanEval, 397 MBPP). Each has a fixed-signature prompt, a reference Python solution (HumanEval `canonical_solution`, MBPP `code`), Python tests, and an assert-based C++ test program. MultiPL-E also provides type-annotated Python prompts. Sources are pinned in `configs/datasets.yaml`.
* **Selection:** a task is kept if (a) a C++ harness exists, (c) its types map unambiguously to C++, which excludes 41 tasks whose signatures need `std::any` or `std::optional` (`std::tuple` and `std::map` are kept), and (d) its reference solution has the signature the harness calls. MBPP reference solutions come from MBPP's sanitized release, the version MultiPL-E built its tests and signatures from; MBPP's original release takes extra C-style length arguments or uses other names in 40 tasks, which an earlier version of this design excluded. Criterion (d) now excludes 2 MBPP tasks (`mbpp_56_checks`, `mbpp_627_find_First_Missing`); they are excluded from the whole study, not only from the oracle conditions. Each excluded task is listed once, under the first criterion it fails, with its reason (`data/tasks/exclusions.csv`).
* **Reference check (criterion b, recorded but not applied):** every published reference solution is run against MultiPL-E's typed Python tests. 14 fail, because MultiPL-E rewrote the tests for typed signatures that translate to C++: 10 MBPP solutions return tuples where the tests now expect lists, 3 return a regex match object where the tests now compare with `True`/`False`, and `HumanEval_151_double_the_difference` receives floats where the canonical solution expects integers. Each has a corrected reference, one noted edit in `corrections/references_corrected.yaml` (made by Claude), and A-oracle, B-oracle, and the few-shot Python examples start from it. The published references are kept beside the corrected ones (`reference_python` and `reference_python_corrected` in `data/tasks/tasks.jsonl`), and `data/tasks/reference_check.csv` records both outcomes. Under MBPP's original release, 32 references failed; 18 of them only because that release predates the task revisions MultiPL-E's tests follow (`report/notes.md`).
* **Few-shot hold-out:** three HumanEval tasks that pass (a), (c), and (d) are set aside as few-shot examples (Section 4.3) and are not evaluated: `HumanEval_14_all_prefixes`, `HumanEval_28_concatenate`, `HumanEval_153_Strongest_Extension`. **512 tasks** remain (152 HumanEval, 360 MBPP), and all of them are used.
* **Recorded corrections:** `study dataset` applies three scripted corrections to benchmark text, each listed per task with the line before and after in `data/tasks/corrections.csv`: the harness's `::NAME` reference (Section 4.9); "cppthon", MultiPL-E's substitution of "cpp" for "py" inside "python", which becomes "C++" in C0 prose and "python" again inside URLs; and the `typing` names (`Union` and similar) that nine typed Python prompts use without importing. Generated code is never edited.
* **Harness validation:** `study check-harness` checks every kept task (`data/tasks/harness_validation.csv`):
  * the harness compiles against a stub of the published signature;
  * no two asserts expect different results for the same call;
  * for HumanEval, the harness accepts HumanEval-X's hand-written C++ solution, wrapped by the same adapter as py2many's output (Section 4.7), with the tool's function name taken from HumanEval-X's own declaration. Where a published solution passes HumanEval-X's own tests but not MultiPL-E's, a corrected solution (`corrections/humaneval_x_corrected.yaml`, with a note on each, made by Claude) is checked beside it.
* **Harness-defect tasks:** 16 tasks cannot be passed as published. 15 fail the stub compile: 12 use a `Union_…` type defined only in the C0 prompt, `mbpp_568_empty_list` uses `std::map<std::nullopt, std::nullopt>`, `mbpp_230_replace_blank` has a parameter named `char`, and `mbpp_563_extract_values` has a malformed string literal. `HumanEval_92_any_int` compiles, but two of its asserts make the same call with opposite expected results. All 16 stay in the study. `study classify-failures` assigns every attempt on them a cause from its compiler output, and headline metrics are reported with and without them.
* **HumanEval-X results:** 139 of the 152 evaluated HumanEval harnesses accept the published solution, and 148 with the corrected ones. Of the 13 published failures, 4 are defect tasks; 8 use a different container than MultiPL-E (e.g., `vector<int>` where the harness expects `std::tuple<long, long>`), which the adapter cannot convert, and their corrected solutions change only the container; and `HumanEval_71_triangle_area`'s solution does not round to 2 decimals as the prompt asks, which HumanEval-X's own tests tolerate (they allow an error of 0.01) and MultiPL-E's do not. Its corrected solution rounds. For MBPP, and for HumanEval tasks HumanEval-X cannot validate, tasks that fail in every condition are inspected by hand for harness errors.

### 4.2 Conditions
Five conditions form three branches:

| Condition | Input | Translator | LLM calls |
| :--- | :--- | :--- | :--- |
| **C0** (direct generation) | MultiPL-E C++ prompt | none | 1 (generate C++) |
| **A** | LLM-written Python (stage 1) | py2many | 1 (stage 1) |
| **B** | LLM-written Python (stage 1) | same LLM | 2 (stage 1 + translation) |
| **A-oracle** | Reference Python | py2many | 0 |
| **B-oracle** | Reference Python | same LLM | 1 (translation) |

* **Shared input:** within a configuration and run, A and B translate the *same* stage-1 Python, and the oracle conditions translate the same reference Python, so differences within a branch come only from the translation step.
* **Cost floor:** A-oracle uses no tokens and sets the floor against which LLM translation (B-oracle) is priced.
* **Rejection:** a transpiler that rejects its input (unsupported construct, crash, timeout, or output without the target function) counts as a failure at the *transpiler rejection* step.
* **Excluded: Shed Skin.** Shed Skin, the other maintained Python-to-C++ compiler, was considered and excluded. It compiles only an implicitly statically typed subset of Python, and its output depends on its own C++ runtime and the Boehm garbage collector, which conflicts with the sanitizers every other condition is tested under. Evaluating it would have needed a separate harness (a Python extension module tested without sanitizers). The rule-based findings are scoped to py2many.

### 4.3 Model Configurations
Every LLM call runs in one of three configurations:

| Configuration | Thinking | Examples | Where the extra tokens go |
| :--- | :--- | :--- | :--- |
| **baseline** | off | none (zero-shot) | — |
| **few-shot** | off | three held-out tasks | input |
| **thinking** | on | none (zero-shot) | reasoning |

* **One configuration per pipeline:** all LLM calls in a pipeline use the same configuration. In B under *thinking*, both stage 1 and the translation think; under *few-shot*, both get examples.
* **Examples by call type:** C0 calls get C++ solutions, stage-1 calls get Python solutions, and translation calls get Python–C++ pairs.
  * **Python:** the task's reference solution, prepared like every other translator input (Section 4.4), serves as both the stage-1 answer and the translation input.
  * **C++:** MultiPL-E provides no C++ solutions, so the examples come only from HumanEval-X: its declaration plus canonical solution, unedited (`prompts/fewshot/examples.yaml`). `HumanEval_14_all_prefixes` was kept, and the other two were drawn at random (seed 680) from the HumanEval tasks whose HumanEval-X solution passes MultiPL-E's harness unchanged with exactly the prompt's types, outside the pilot sample and the defect tasks. HumanEval-X uses `int` where MultiPL-E uses `long`, so no example shows a `long` signature, though most MBPP tasks use one. Its boilerplate `#include` lines (some unused) and `using namespace std;` stay, which may lengthen few-shot outputs.
  * **Verification:** `study dataset` refuses to build unless each reference passes its Python tests, and each C++ example matches HumanEval-X's text and passes its task's corrected harness.
* **Parallel prompts:** the C0 and stage-1 prompts are identical apart from the programming language.
* **Thinking switch:** thinking is turned on or off with Qwen3's chat-template switch (`enable_thinking`), not the `/think` and `/no_think` soft switches, so the switch never appears in the prompt text.

### 4.4 Input Preparation
* **Annotation:** py2many needs type hints, which MBPP solutions and model-written Python do not always have. **Every** Python input, both stage-1 Python and the reference Python used by the oracle conditions, is run under **RightTyper** against its task's Python tests, and the inferred argument and return annotations are written into the source. RightTyper runs with **call sampling disabled** and keeps every observed type (`--no-sampling --use-top-pct 100`; the default of 80% would drop rare call traces), so the annotations are complete and repeatable; the test suites are small enough that this costs little. It keeps existing annotations (MultiPL-E's typed signatures), and it still writes annotations when tests fail.
* **Normalization:** an AST round trip strips docstrings and comments, `if __name__ == "__main__":` blocks, and top-level statements other than imports, definitions, and constant assignments. Every removal is logged. It runs both before and after RightTyper, so py2many and the LLM translator see byte-identical text. The stage-1 Python pass rate is measured on the raw, un-normalized output.
* **Same input for every translator:** within a pipeline, the same annotated, normalized file goes to py2many and to the LLM translator, so neither gets type information the other lacks, and the LLM cannot re-solve the task from the problem description.
* **Failure handling:** if a stage-1 solution crashes before the target function is called (importing it fails, since every test suite calls the target first), it is passed on without annotations, and this is recorded.
* **Cost:** RightTyper's run time counts toward the time cost of each Python pipeline.
* **Limitations:** annotations reflect only the types the tests exercise, and they leak a little test information (types, never values) to every translator equally (Section 9).

### 4.5 Model, Inference & Sampling
* **Model:** **Qwen3-8B**, quantized to 4 bits (Q4_K_M), which fits entirely on the 10 GB RTX 3080 (memory peaked at 8.8 GB in the pilot, with the card also driving a display), served with **llama.cpp**. Qwen3 switches between thinking and non-thinking modes within one set of weights, so the thinking configuration changes only whether the model reasons, not which model runs.
* **Sampling:** Qwen3's recommended settings for each mode. Greedy decoding is not used: the model card warns that in thinking mode it causes performance degradation and endless repetition. Using the thinking settings in both modes would remove the sampling difference between them, but it would run non-thinking calls off their recommended settings; the difference is reported as a threat to validity (Section 9).

  | Mode | Temperature | Top-p | Top-k | Min-p |
  | :--- | :--- | :--- | :--- | :--- |
  | Thinking | 0.6 | 0.95 | 20 | 0 |
  | Non-thinking | 0.7 | 0.8 | 20 | 0 |

* **Seeds:** fixed per (task, call type, configuration, run), so a rerun on the same setup should repeat, though GPU inference is not bit-for-bit deterministic.
* **Generation cap:** 16,384 generated tokens per call. In the pilot no thinking call reached it (longest 14,608); one non-thinking call did, in a repetition loop. A call that hits the cap counts as a failure at the *truncation* step and is still charged its tokens; the truncation rate is reported for every condition. The main run starts with this cap, and it is confirmed once run 1 has been generated and evaluated (Section 13).
* **Serving:** calls run one at a time (one llama.cpp slot, 20,480-token context), with prompt caching off so that prefill time reflects the full input, on a fixed GPU, model file, and llama.cpp build. Each run walks its generation units (C0; stage 1 with its B translation; B-oracle; A-oracle; for every task and configuration) in a fixed shuffled order, so that drift in GPU speed cannot line up with any one condition.

### 4.6 Measurement
* **Input tokens:** the prompt token count reported by the server.
* **Reasoning tokens:** the `<think>…</think>` span, tokenized with the model's own tokenizer.
* **Output tokens:** the remaining completion tokens (the visible answer).
* **LLM time:** prefill and decode time per call, from llama.cpp's per-request timings.
* **Deterministic stages:** annotation, transpilation, compilation, and testing are timed separately with wall-clock timestamps.
* **Logs:** every call's prompt, raw response, reasoning trace, token counts, and timings are written to the run directory and committed, so every reported number can be recomputed without regenerating anything.

### 4.7 Tools, Adapters & Sandbox
* **py2many** (MIT), version 0.9, run as `py2many --cpp --ignore-formatter-errors`, never with `--llm`. C++17 or later is required for its advanced features. Its output depends on the header-only library `cppitertools`, installed in the sandbox image.
  * **Rejection:** py2many rejects an input by writing `FAILED` as its output and exiting 0, so rejection is detected from the output. A crash, a timeout, no output, or output without the target function also counts as rejection.
  * **Acceptance:** any other output is accepted, including output with warnings or placeholder comments. If it then fails (e.g., missing headers or calls to Python builtins, which py2many 0.9 emits for some inputs), the failure is charged at its own step.
  * **Adapter diagnostic:** py2many's output is also compiled on its own (`-fsyntax-only`). The result is recorded but never scored, so adapter-caused failures can be told apart from py2many's.
* **RightTyper:** see Section 4.4.
* **Interface adapter:** py2many chooses its own types (e.g., 32-bit `int`, containers by reference such as `std::vector<int>&`), while MultiPL-E's harness calls 64-bit `long` and `std::vector<long>`. A thin wrapper with the harness's exact signature converts the arguments, calls the generated function, and converts the result back.
  * It never edits generated code; the generated code is wrapped in a namespace so the adapter can take the function's name, and the adapter calls it as `ns::NAME`.
  * It is fixed per tool, not per task: a small set of conversion rules, applied recursively, covers MultiPL-E's types (`long`, `double`, `bool`, `std::string`, vectors, tuples, maps).
  * It converts values exactly as C++ would and never widens a tool's types. A test value that does not fit py2many's 32-bit `int` overflows and counts against py2many.
  * The LLM translator needs no adapter, because it is given the harness signature (Section 4.8).
* **Sandbox:** all generated code runs in a network-isolated Docker container (`docker/sandbox/`) with all capabilities dropped, no new privileges, and the resource limits in `configs/experiment.yaml` (2 GB of memory, one CPU, 256 processes).
  * **Common flags (all conditions):** `g++ -std=c++17 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer -Wall -Wextra`. Warnings are recorded but never cause a failure.
  * **Tool-specific additions:** only what a tool's output needs to build, e.g., the `cppitertools` include path.
  * **Sanitizer runtime options:** `ASAN_OPTIONS=detect_leaks=1` and `UBSAN_OPTIONS=halt_on_error=1:print_stacktrace=1`, so UBSan stops at its first report instead of continuing. The sanitizer kind is recorded. Uncaught exceptions and aborts with no sanitizer report count as failed tests.
  * **Timeouts:** Python tests 10 s, RightTyper 30 s, py2many 60 s, compilation 60 s, C++ tests 10 s.
* **Pinning:** the Qwen3-8B GGUF file (repository, revision, and sha256) and the llama.cpp build are checked at every run session, which refuses a file or build that differs from its pin. The sandbox base image is pinned by digest, its apt packages and every Python package by version, and `cppitertools` by commit.

### 4.8 Prompt Design
Templates are versioned in `prompts/`. All calls use the model's chat template and one shared system prompt asking for exactly one fenced code block.
* **C0 and stage 1 are parallel:** identical instruction text apart from the language; inputs are MultiPL-E's C++ and typed-Python prompts for the same problem. MultiPL-E's machine-translated C++ examples are harder to read than the Python originals (e.g., `(std::vector<float>({(float)1.0f, ...}))` vs. `[1.0, ...]`), a small handicap for C0 that is reported, not corrected.
* **Target signature for the LLM translator:** the translation prompt includes the exact C++ signature the harness calls. It specifies only the interface, not the problem. py2many does not receive it; its type differences are handled by the adapter. This asymmetry is reported (Section 9).
* **Faithfulness instruction:** the translation prompt asks for C++ that behaves exactly like the Python for every input, not for a correct solution, so any bug fix is a deviation from the instructions (silent repair, Section 6).
* **Output contract:** every prompt asks for the complete function (signature and body), with no `main()`, tests, or example usage.

### 4.9 Extraction, Assembly & Compilation
**Extraction rules (LLM responses).** Fixed before the main run; each failure is recorded with a reason code.
0. **Visible answer only:** code is extracted from the text after `</think>`. Code inside the reasoning trace is never used as the answer; it is analyzed only by the Python-draft detector (Section 6).
1. **No fenced code block:** extraction failure.
2. **Multiple code blocks:** the block that defines the target function (matched by name and language) is used. If none does, extraction failure.
3. **A `main()` function in the output:** failure ("extra main"; it would conflict with the harness's `main()`).
4. **Helper functions, structs, and constants:** kept.
5. **Target function inside a class or namespace:** signature/interface mismatch, because the harness calls a free function.
6. **`using namespace std;`, missing `std::` prefixes, and similar:** left as generated. The code either compiles or it does not.

**Assembly.** Each C++ output becomes one translation unit: the generated code (with any `#include` lines the model or tool produced) **first**, then the test harness with its own includes, so the harness's includes cannot rescue the generated code.

**Harness reference.** MultiPL-E's harness binds the function with `auto candidate = NAME;`. The study's script rewrites this to `auto candidate = ::NAME;` (recorded in `data/tasks/corrections.csv`), so the harness always names the global function. Without it, the adapter's namespace (Section 4.7) would let an unqualified name resolve to the wrong function.

**Scoring.** One track: outputs are compiled and tested exactly as extracted. No format repairs are applied.

### 4.10 Pilot
Before the main run, every condition and configuration ran on a fixed random sample of 60 of the 474 tasks the study had then (seed 680): pilot-01 is run 1 on the sample and pilot-02 is run 2. The sample stays as drawn after the task set grew to 512. Five sample tasks have a different oracle input since (`mbpp_406`, `478`, `628`, `631`, `783`; Section 4.1), and the pilot's few-shot examples were replaced, so neither carries over to the main run. The pilot settles the values marked tentative and checks the pipeline:
* Reference solutions pass their Python tests (criterion b, now recorded rather than applied; Section 4.1), and adapted HumanEval-X solutions pass the C++ harness.
* The py2many adapter works, and RightTyper's annotations are accepted by py2many.
* Extraction failure rate, and py2many's support rate on stage-1 Python (if very low, the stage-1 prompt is revisited).
* Throughput (tokens per second), thinking-trace lengths, and truncation rate at the cap; the quantization level that fits the RTX 3080's memory.
* Run-to-run variation, to confirm that three runs are enough (Section 7).
* Development traces for the Python-draft detector (Section 6).

Every change made because of the pilot is documented (`report/notes.md`), and the main run starts from a frozen configuration. Pilot tasks are part of the full task set, so pilot-driven tuning is reported as a threat to validity.

**Checks after each main run:** no call reports cached prompt tokens, no step is recorded twice, no sandbox error is left unevaluated, A-oracle's outputs match the earlier runs (Section 7), and truncation rates are in line with the pilot. Their acceptance thresholds, along with the generation cap, are confirmed once run 1 has been generated and evaluated, before runs 2 and 3 (Section 13).

---

## 5. Metrics

**Cost of a condition on a task:** the sum of its LLM calls' tokens, split into input, reasoning, and output, and the sum of its stages' times. Each pipeline is charged the full cost of its stage 1, even though A and B share the same stage-1 output.

| Metric | RQ | Definition |
| :--- | :--- | :--- |
| **Tokens per correct solution** (primary) | 2, 3 | All tokens (input, reasoning, and output) spent on all tasks, failures included, ÷ number of tasks solved. Computed per run. Generated tokens (reasoning + output) are reported alongside. |
| **Seconds per correct solution** (primary) | 2, 3 | All charged seconds (prefill, decode, annotation, transpilation, compilation) spent on all tasks, failures included, ÷ number of tasks solved. Computed per run. Test time is reported separately, and stage-1 Python tests are never charged. |
| **Wall time** | 2, 3 | Secondary: the elapsed time of each condition's generation steps per task, from its first step's start to its last step's end, without evaluation. B's excludes the stage-1 py2many step, which is not part of B's workflow. |
| **pass@1** | 1–3 | Share of tasks whose C++ compiles, runs without a sanitizer error or timeout, and passes every test, averaged over runs. $k = 1$ because each pipeline delivers one solution per task. |
| **Tokens by kind and stage** | 1–3 | Input, reasoning, and output tokens per call, summed per stage and condition; reported as totals and per-task medians (token counts are heavy-tailed). |
| **Time by stage** | 1–3 | Prefill, decode, annotation, transpilation, compilation, testing. |
| **Truncation rate** | 1–3 | Share of calls that hit the generation cap. |
| **Stage-1 Python pass rate** | 1 | Share of tasks whose stage-1 Python passes its Python tests (compared with C0's C++ pass@1 for RQ1). |
| **Python-draft rate** | 1, 2 | Share of reasoning traces containing Python not copied from the prompt, and the tokens inside it: in C0 traces (RQ1) and translation traces (RQ2). |
| **Transpiler support rate** | 2 | Share of inputs for which py2many produces C++ rather than rejecting them; reported separately for reference and stage-1 Python. |
| **Stage-1 outcome breakdown** | 2 | Python pass/fail × C++ pass/fail for A and B, with the tokens spent on each outcome. |
| **Silent repair rate** | 2 | Share of tasks with failing stage-1 Python whose LLM translation passes. |

**Reporting rules.**
* The number of tasks solved is shown next to every per-correct-solution ratio, so a small denominator is visible.
* RQ3 repeats every metric for each configuration.
* HumanEval and MBPP are reported separately as well as combined.
* Headline metrics are given both with and without the 16 harness-defect tasks (Section 4.1).
* The token total counts few-shot's extra input tokens in full, so few-shot looks more expensive by tokens than by time; this is stated wherever few-shot costs are reported.
* pass@1 and cost are also reported at simulated lower caps (2,048, 4,096, and 8,192 tokens), computed exactly from the traces generated under the full cap.

---

## 6. Failure Accounting, Silent Repair & Python Detours

### 6.1 Failure steps
Every failure is assigned to the first step at which it occurs: **truncation**, **extraction**, **transpiler rejection**, **compilation error**, **sanitizer error**, **timeout**, or **failed test**. Classification is automatic; there is no manual failure taxonomy. On the 16 harness-defect tasks, `study classify-failures` also gives each attempt a cause from its compiler output, separating the harness's defect from the answer's own errors.

### 6.2 Stage-1 outcomes and silent repair
For A and B, each task's stage-1 outcome is recorded:

| | C++ passes | C++ fails |
| :--- | :--- | :--- |
| **Python passes** | success | translation error |
| **Python fails** | **silent repair** | generation error |

This shows whether tokens were lost to a wrong first stage or a failed second one. A silent repair is an *unfaithful* translation, since the translation prompt asks for exact behavior. In thinking mode, the translator's reasoning trace shows whether it re-solved the task. Only the LLM translator can repair: py2many translates construct by construct, and oracle input passes its tests for every task (the corrected reference where one exists, Section 4.1). Because the tests are weak (Section 9), some "repairs" may be coincidental passes.

### 6.3 Spontaneous Python detour detector
In thinking mode, every C++-producing reasoning trace (C0, B, B-oracle) is checked for Python drafts. The detector is deterministic and rule-based:
1. **Find code regions:** fenced blocks (a `python`/`py` tag means Python, a `cpp`/`c++` tag means C++, untagged blocks are classified in step 2), and unfenced runs of two or more consecutive code-like lines (indentation, lines ending in `:`, `;`, or a brace, high symbol density). Inline code inside prose is ignored.
2. **Classify each region:** Python if it parses with Python's `ast` but not cleanly with a C++ parser (`tree-sitter-cpp`). Markers break ties: Python-only (`def f(x):`, `elif`, `for x in …:`, `self.`, `True/False/None`, `and/or/not`, comprehensions) versus C++-only (trailing `;`, `std::`, `#include`, typed declarations). Pseudocode counts as Python only if it parses as Python.
3. **Separate quoting from drafting (translation calls only):** each normalized Python line (whitespace trimmed, comments dropped) is compared with the Python in the prompt using `difflib`. A line identical or nearly identical (similarity ≥ 0.9) is a **quotation**; a similar but changed line is a **rewrite**; a line with no similar input line is a **new draft**. Rewrites and new drafts both count as drafting.
4. **Count tokens:** each draft region is tokenized with Qwen3's tokenizer to give draft tokens as a share of reasoning tokens.
5. **Report what kind of Python each trace holds** (added 2026-11-04, **Nicholas**). A trace's `has_draft` keeps its meaning, and these categories explain it:
   * Each Python region is a **quotation** (every line copied from the prompt, not a draft), an **edited copy** (some lines copied, some changed, which covers "corrected" code), or a **new draft** (no lines copied).
   * Python inside prose is counted separately and never makes a trace a draft: **referenced** (the fragment is in the prompt), **new** (clear Python syntax that isn't), or **ambiguous** (valid in both languages). These counts are exploratory, because short fragments can't be classified reliably.

Rules tuned on the development set (2026-11-04): a Markdown list item is prose and never forms a region; a bare `...` line marks skipped code and is ignored; a region holding only comments is not a region; and in C0 traces, `>>>` example lines copied from the prompt are quotation.

**Validation (single researcher):**
* A short labeling guide (draft, quotation, rewrite, pseudocode, inline mention) is written before labeling.
* Traces are labeled before seeing the detector's output.
* About 100 traces, split between C0 and translation calls and over-sampling detector-positive traces, are divided into a **development set** (from the pilot, used to tune rules) and a **held-out set** (used once to report precision and recall after the rules are frozen).
* With no second labeler, the guide, labels, and detector rules are released so others can check them.

**Analysis:** each task runs three times, so runs that drafted in Python and runs that did not can be compared on the same task, which controls for task difficulty.

---

## 7. Runs & Statistical Analysis
* **Runs:** three sampled runs of every LLM condition in every configuration. pilot-02 showed little run-to-run variation where prompts were unchanged, and the bootstrap resamples tasks, so the 512 tasks narrow the intervals more than extra runs would (`report/notes.md`).
* **Transpiler-only conditions:** A-oracle is rerun in every run alongside the others, and its outputs (annotated Python, C++, test results) are compared across runs to confirm determinism. Any difference is reported, with the stage that changed.
* **Spread:** reported as the range of each run's aggregate.
* **Confidence intervals:** all comparisons are paired by task. Every difference in tokens, time, or pass@1 carries a 95% bootstrap confidence interval from resampling tasks together with their runs.
* **Primary comparisons:**
  * **RQ1:** C0 vs. stage 1 in the same configuration (tokens, time, pass rate), plus the Python-draft rate in C0 traces.
  * **RQ2:** A and B vs. C0 in the same configuration, interpreted with the stage-1 outcome breakdown; A-oracle vs. B-oracle isolates translation cost.
  * **RQ3:** thinking and few-shot vs. baseline, for every condition.
* **External reference points (not baselines):** MultiPL-C2C's Python-to-C++ pass@1 for GPT-3.5 (76.6% zero-shot, 84.3% four-shot) for B-oracle, and Pan et al.'s finding that a transpiler can beat an LLM, which A-oracle vs. B-oracle revisits from a dynamically typed source.
* **Frozen settings:** prompts and transpiler settings are fixed before the main run and shared by every condition.

---

## 8. Compute Budget
* Each configuration and run needs **2,048 LLM calls**: C0, stage 1, and the two translation steps on 512 tasks each.
* **Measured (pilot-01, 60 tasks, one run):** decoding at 111 tokens per second (`llama bench`: 119 at an empty context, 84 at 16k); thinking calls generated a median of 1,748 tokens (mean 2,392, p90 4,280).
* **Projection to 474 tasks** (95% bootstrap intervals over tasks): about 11.4 GPU-hours per thinking run (9.8–13.3), 1.0 per baseline run, and 0.5 per few-shot run, so about **39 GPU-hours** for three configurations × three runs (33–45).
* **Check (pilot-02, run 2 on the same 60 tasks):** LLM time scales to 13.4 GPU-hours per run (thinking 11.9, baseline 1.0, few-shot 0.5), or about 40 GPU-hours for three runs.
* **Scaled to 512 tasks:** the task set grew from 474 after the pilot (Section 4.1), so pilot-02's rate gives about 14.5 GPU-hours per run, or about **43 GPU-hours** for three runs.
* **Wall time:** about 18 hours per run, including RightTyper, py2many, compilation, and tests, which run on the CPU and are not counted in GPU-hours. Three runs take about **53 hours**.
* **Money:** inference is local, so there is no per-token charge. Every result is reported with its tokens and time.

---

## 9. Threats to Validity

**Primary threats (as in the proposal):**
* **Contamination:** HumanEval, MBPP, or their reference solutions may be in Qwen3's training data. A recalled solution needs little reasoning, so thinking costs measured here may understate costs on new problems, and memorization may favor C0 and the oracle translations.
* **Limited test suites:** MBPP has three tests per task, so wrong code can pass, which inflates the number of solved tasks and makes cost per correct solution look lower. Python-to-C++ semantic bugs (floor division on negatives, integer overflow, empty inputs) are exactly the edge cases sparse tests miss. RightTyper's annotations come from the same tests, so types reflect what is tested, not what is always correct.
* **Pipeline differences:**
  * Only the LLM translator sees the target signature. py2many picks its own types and relies on the purpose-built adapter, whose gaps would show up as failures charged to py2many.
  * Thinking and non-thinking modes use different recommended sampling settings, so the thinking comparison also changes temperature and top-p slightly.

**Further threats (for the final report):**
* **Time depends on the setup:** one GPU, one quantization, one inference engine, no batching. Per-call decode rates are reported so times can be recomputed for other hardware.
* **Token counts are tokenizer-specific:** only ratios within the study carry over to other models.
* **The cap shapes thinking-mode results:** truncated traces count as failures and are charged the full cap.
* **Pilot tuning:** pilot tasks are part of the main task set. The generation cap and the acceptance thresholds for the after-run checks are confirmed after run 1 of the main run, so run 1's data informs them.
* **Benchmark defects:** 16 tasks cannot be passed as published (Section 4.1). They stay in the study, which lowers every condition's pass@1. Headline metrics are also given without them.
* **Corrected references:** 14 oracle inputs are hand edits by Claude (one line each, listed with notes in `corrections/references_corrected.yaml`), not published solutions.
* **Reference solution style:** oracle results reflect human-written benchmark Python, which is sometimes unidiomatic (especially MBPP).

**What is not measured:** one model, one transpiler, and one hardware configuration; single-function problems; single-shot pipelines rather than agents that iterate on test feedback; the runtime performance of the generated C++; hosted-API prices. The scope fits one researcher in a single semester.

---

## 10. Data Licensing & Release
* **MultiPL-E:** the GitHub repository (typed Python sources) uses a BSD 3-Clause license with an added clause: its contents may not be used as training data for any machine learning model. The Hugging Face dataset (C++ prompts and tests) is listed as MIT. The stricter license is treated as governing.
* **HumanEval:** MIT. **MBPP:** CC BY 4.0. **HumanEval-X:** Apache-2.0 (harness validation and the C++ few-shot examples).
* **Use:** evaluation only. No model weights are trained or updated. Few-shot examples are in-context and are not training.
* **Release:** the released dataset (prompts, raw responses, reasoning traces, logs) contains MultiPL-E-derived text, so it ships with MultiPL-E's license text, copyright notice, and disclaimer, so the no-training clause carries over, plus attribution for HumanEval, MBPP, and HumanEval-X.

---

## 11. Timeline & Milestones
* **Week 1:** task curation, sandbox image, evaluation harness with per-call token and timing logs.
* **Weeks 2–3:** RightTyper step, py2many integration and adapter, prompts and few-shot examples (including the C++ example solutions), detector development; pilot; configuration frozen at the end of week 3.
* **Weeks 4–5:** main runs: three configurations × three runs (about 43 GPU-hours, about 53 hours of wall time), conditions interleaved.
* **Weeks 6–7:** detector validation on held-out labels, analysis, and final report.
* **Week 8:** buffer for overruns.

---

## 12. Deliverables & Contributions
* **A stage-by-stage cost record** of generating correct C++ directly and through a Python detour: input, reasoning, and output tokens and wall-clock time, with and without thinking.
* **A transpiler comparison:** whether a zero-token transpiler can replace the LLM's translation step, with cost calculated per correct solution.
* **A comparison of spending tokens on reasoning** against spending them on few-shot examples, for C++ generation and translation.
* **A public harness:** pipeline code, prompts, sandbox definition, raw responses, reasoning traces, and per-call token and timing logs, so every reported number can be recomputed. The detector's labeling guide, labels, and rules are included.

---

## 13. Open Items

Decisions and details that were open while the study was designed, with how each was resolved. Two items wait on run 1 of the main run: the generation cap and the acceptance thresholds for the after-run checks. The optional conditions and the schedule items are also still open.

### Measurement & analysis
* **Primary token count:** resolved. The headline counts all tokens in one total (input, reasoning, and output), and generated tokens (reasoning + output) are reported alongside. A single total makes few-shot, with its extra input tokens, look more expensive than its time cost suggests. This is stated where few-shot costs are reported.
* **Which stages count toward time:** resolved. Generation (prefill and decode), annotation, transpilation, and compilation are charged. Test time is reported separately, since testing is evaluation rather than part of producing a solution. Stage-1 Python tests are never charged. Each condition's wall time is reported as a secondary measure (Section 5).
* **Number of runs:** resolved: three. pilot-02 showed little run-to-run variation where prompts are unchanged (`report/notes.md`).
* **Generation cap:** run 1 uses 16,384. The cap is confirmed after run 1 has been generated and evaluated, from its truncation rates, before runs 2 and 3. Raising it would mean redoing run 1, since a main run refuses to resume after its configuration changes. pass@1 and cost at simulated lower caps (2k, 4k, 8k) are computed exactly from the traces and reported (Section 5).
* **Sampling settings:** resolved. Qwen3's recommended settings for each mode (Section 4.5). The thinking settings for both modes would remove the sampling confound, but they would run non-thinking calls off their recommendation. The confound is reported (Section 9).
* **Adapter diagnostic:** resolved. py2many's output is also compiled on its own with `-fsyntax-only`, and the result is recorded but never scored (Section 4.7).

### Optional conditions & checks
Not part of the main run. Each can be considered after it.
* **"Think once" B variant:** thinking in stage 1, non-thinking translation. About 1.5 GPU-hours for three runs; tests whether translation needs reasoning and how much silent repair comes from translation reasoning.
* **Contamination check:** a small set of problems published after Qwen3's release.
* **Stronger tests:** EvalPlus MBPP+/HumanEval+ (Python tests; would need translation to C++ or differential testing against the reference Python).
* **Signature effect:** B-oracle without the target signature on a sample of tasks.

### Dataset
* **Selection criterion (c), exact rule:** resolved. Signatures that need `std::any` or `std::optional` are excluded (41 tasks); `std::tuple` and `std::map` are kept.
* **Selection criterion (b):** resolved. It is recorded, not applied. The 14 tasks whose published reference fails MultiPL-E's typed Python tests stay in the study, and the runs use their corrected references (Section 4.1).
* **Proposal disagreement:** the proposal still lists "its reference solution passes its own tests" as a selection rule, and its task counts and references predate the 512-task set and the HumanEval-X few-shot examples. The design follows the decisions above, and the proposal needs updating to match (Nicholas's edit).
* **Prompt cleanup:** MultiPL-E's C++ prompts replace "python" with "cpp", producing "cppthon" in 133 prompts. Resolved: a script replaces it with "C++" in prose and "python" in URLs, and every change is recorded per task in `data/tasks/corrections.csv`.
* **MBPP reference solutions:** resolved (2026-10-28). They come from MBPP's sanitized release, the version MultiPL-E built its tests from. MultiPL-E's typed signature is merged onto the `code` body where the function name and parameter count match; the 2 tasks where they do not are excluded (criterion d). Under the original release, 40 were excluded, and 38 of them join the study.
* **HumanEval-X adaptation rules:** resolved. Each solution is wrapped by the same adapter as py2many's output rather than rewritten, with the tool's function name taken from HumanEval-X's own declaration, which also covers its five misspelled names. Section 4.1 gives the results, including the 9 corrected solutions and the `HumanEval_71_triangle_area` diagnosis.
* **Few-shot examples:** resolved (2026-10-28). The held-out tasks are `HumanEval_14_all_prefixes`, `HumanEval_28_concatenate`, and `HumanEval_153_Strongest_Extension`, the last two drawn with seed 680. The C++ solutions are HumanEval-X's, unedited, and verified against the corrected harnesses (Section 4.3). Using HumanEval-X this way adds it to the proposal's references.

### Tools & integration
* **RightTyper:** resolved. RightTyper 0.1.0 spells "call sampling disabled" `--no-sampling`, and it runs with `--use-top-pct 100`. It keeps existing annotations, and it writes annotations even when tests fail. In pilot-01, all 240 inputs (stage 1 in three configurations, plus the references) were annotated with no annotations missing.
* **py2many runtime:** resolved. Its output needs no runtime beyond `cppitertools`. Output with warnings or placeholder comments is accepted, and later failures are charged at their own step. When py2many 0.9 leaves out headers or calls Python builtins, the compile fails and counts against py2many (Section 4.7).
* **Stage-1 Python extraction:** resolved. The same extractor and rules apply, with Python fence tags, and the block is matched by the Python function name. The extra-`main()` rule applies to C++ only. `HumanEval_23_strlen` is the one task whose Python name (`strlen`) differs from its C++ name (`string_length`).
* **Thinking switch in llama.cpp:** resolved. `enable_thinking` passed per request through `chat_template_kwargs` matched the presence of reasoning on all 720 pilot calls, with configurations interleaved on one server.

### Pilot
* **Sample:** resolved. 60 tasks were drawn at random (seed 680) from the 474 the study had then. pilot-01 is run 1 on the sample, and pilot-02 is run 2. `study pilot` is not re-run: on 512 tasks it would draw a different sample.
* **Timeouts and resource limits:** resolved and frozen in `configs/experiment.yaml` (Section 4.7).
* **Acceptance thresholds:** confirmed together with the generation cap, after run 1 has been generated and evaluated (Section 4.10).

### Pinning, environment & repo
* **Versions to pin:** resolved. The following are pinned in `docker/sandbox/` and `configs/`:
  * the Qwen3-8B GGUF file (repo, revision, and sha256) and the llama.cpp build, both checked at every run session;
  * the sandbox base-image digest and apt packages;
  * every Python package, including py2many, RightTyper, and `tree-sitter`/`tree-sitter-cpp`;
  * the `cppitertools` commit.
* **Hardware:** resolved. RTX 3080, 10 GB, also driving a display; Q4_K_M with a 20,480-token context fits fully on the GPU.
* **llama.cpp server settings:** resolved. 20,480-token context, one slot (`--parallel 1`), and prompt cache off, both on the server (`--no-cache-prompt`) and per request.
* **Repo alignment:** resolved.
  * `configs/experiment.yaml` has the Qwen3-8B configurations, sampling, cap, and run count.
  * The Qwen2.5 model configs are removed.
  * The sandbox image no longer installs `lizard`, `clang-tidy`, or `python3.12-dev`.
  * `taxonomy/codebook.md` is marked obsolete.

### Schedule & deliverables
* **Course deliverables:** confirm the report format, page limit, presentation, and code artifact for CSCI680.
* **Calendar dates:** map the 8-week timeline to actual dates, including the week-3 pilot checkpoint.

---

## 14. Changes from the Accuracy-Focused Design
The previous version of this document studied correctness. These parts were removed or replaced:
* **Framing:** accuracy RQs (rule-based vs. neural correctness, failure taxonomy) → cost RQs (tokens and time per correct solution).
* **Models:** Qwen2.5-Coder-7B and 14B (no reasoning tokens) → Qwen3-8B with thinking on and off.
* **Decoding:** greedy, one run → Qwen3's recommended sampling, three runs.
* **Conditions:** Shed Skin (A′, A′-oracle) removed.
* **Configurations:** zero-shot only → baseline, few-shot, and thinking.
* **Scoring:** the second, format-repaired scoring track (R1–R5) removed; one as-generated track.
* **Metrics:** static code-quality metrics (`lizard`, `clang-tidy`) and the compile-error breakdown removed; token split, timing, Python-draft rate, and per-correct-solution costs added.
* **Failure analysis:** manual failure taxonomy with a second rater and Cohen's κ → automatic classification by failure step, plus the Python-draft detector.
* **Statistics:** McNemar's test, Cochran's Q, Holm correction, and Wilson intervals → paired bootstrap confidence intervals.

---

## 15. References
The proposal cites these 10 sources; full entries are in `proposal/references.bib`.
1. Cassano et al., *MultiPL-E*, IEEE TSE 2023 (`cassano2023multiple`).
2. Yang et al., *Qwen3 Technical Report*, arXiv:2505.09388 (`yang2025qwen3`).
3. *py2many* (`py2many`).
4. Dufour, *Shed Skin* (excluded tool) (`dufour2006shedskin`).
5. Altmayer Pizzorno & Berger, *Getting Python Types Right with RightTyper*, arXiv:2507.16051 (`pizzorno2025righttyper`).
6. Wu, Anderson & Guha, *The Best Programming Language for Tokenmaxxing*, arXiv:2607.22807 (`wu2026tokenmaxxing`).
7. Moumoula et al., *XL-CoGen*, arXiv:2509.19918 (`moumoula2025xlcogen`).
8. Tang et al., *Explain-then-Translate* (MultiPL-C2C), Findings of EMNLP 2023 (`tang2023explain`).
9. Zhou et al., *SACTOR*, arXiv:2503.12511 (`zhou2025sactor`).
10. Pan et al., *Lost in Translation*, ICSE 2024 (`pan2024lost`).
