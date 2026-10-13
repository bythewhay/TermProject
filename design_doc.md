# Technical Design Document: Empirical Evaluation of Deterministic vs. Neural Transpilation (Python to C++)

**Author:** Nicholas Whay  
**Target Class:** CSCI680: AI for Software Engineering  
**Instructor:** Prof. Antonio Mastropaolo  
**Date:** October 2026  

---

## 1. Executive Summary
This project investigates the trade-offs between **Symbolic/Rule-Based Transpilation** and **Neural Code Translation (LLMs)** when migrating Python code to C++. The rule-based side uses existing open-source transpilers: **py2many** as the primary tool, with **Shed Skin** as a sanity check on the tasks it supports. The project also tests whether using Python as a concise, human-fluent intermediate representation improves the correctness of generated code compared with generating the more verbose target language directly. It also analyzes net token costs and failure modes.

---

## 2. Research Questions (RQs)

* **RQ1 (Functional Correctness):** How does deterministic/rule-based Python-to-C++ translation (py2many, Shed Skin) compare to ML-based (LLM) translation in terms of compilation rates and unit test pass rates (`pass@1`), both on known-correct reference Python (oracle input) and on LLM-generated Python?
* **RQ2 (Intermediate Representation Efficacy):** Does generating code in a concise intermediate language (Python) before translating to C++ improve target functional correctness compared to direct C++ generation?
* **RQ3 (Token & Computational Cost Efficiency):** What is the net token cost efficiency (input/output tokens) of two-stage Python $\rightarrow$ C++ pipelines versus direct C++ generation?
* **RQ4 (Failure Mode Taxonomy):** What are the characteristic failure modes of deterministic transpilation versus neural LLM translation (e.g., type inference errors and unsupported constructs vs. API hallucinations)?

---

## 3. Experimental Pipeline & System Architecture

```
                                                            [Benchmark Task]
                                                                    │
            ┌─────────────────────────────────┬─────────────────────┴─────────────────────┐
            ▼                                 ▼                                           ▼
 [1. Direct Generation]           [2. LLM Python Pipeline]                      [3. Oracle Pipeline]
     Model: Code LLM                   Model: Code LLM                            Dataset reference
      Prompt -> C++                   Prompt -> Python                             Python (no LLM)
            │                                 │                                           │
            │                                 ▼                                           ▼
            │                      [RightTyper Annotation]                     [RightTyper Annotation]
            │                                 │                                           │
            │                   ┌─────────────┼─────────────┐               ┌─────────────┼─────────────┐
            │                   ▼             ▼             ▼               ▼             ▼             ▼
            │                py2many      Shed Skin        LLM           py2many      Shed Skin        LLM
            │               (Cond. A)    (Cond. A′)     (Cond. B)      (A-oracle)    (A′-oracle)   (B-oracle)
            │                   │             │             │               │             │             │
            ▼                   ▼             ▼             ▼               ▼             ▼             ▼
     {C++ (Cond. 0)}          {C++}         {C++}         {C++}           {C++}         {C++}         {C++}
            │                   │             │             │               │             │             │
            └───────────────────┴─────────────┴─────────────┴───────┬───────┴─────────────┴─────────────┘
                                                                    ▼
                                                      [Automated Evaluation Engine]
                                                  1. `g++` / `clang++` Compiler Check
                                                  2. Functional Unit Tests (with sanitizers)
                                                  3. Static Complexity & Quality Metrics
                                                  4. Python Tests on Stage-1 Python (branch 2 only)
```

---

## 4. Methodology & Experimental Conditions

### 4.1 Test Dataset
* **Dataset:** All eligible tasks (after the selection criteria below) from the 558 HumanEval and MBPP problems with C++ translations in MultiPL-E (161 HumanEval, 397 MBPP); roughly 500 tasks are expected. No subsampling is applied. The existing C++ prompt and test translations in **MultiPL-E** are used rather than writing C++ tests by hand. MultiPL-E also provides type-annotated Python prompts for both benchmarks.
* **Requirements:** Each task includes a ground-truth Python implementation (HumanEval's `canonical_solution` field, MBPP's `code` field), Python tests, and an assert-based C++ test program that calls a fixed, pre-specified function signature.
* **Selection Criteria:** Tasks are included only if (a) a C++ test harness exists in MultiPL-E, (b) the reference Python solution passes its own tests, and (c) the task's input/output types map unambiguously to C++ types (e.g., excluding tasks that return mixed-type values). Excluded tasks and the reasons for excluding them will be reported.
* **Harness Validation:** **HumanEval-X** provides hand-written C++ reference solutions for HumanEval. It is used *only* to check that the C++ test harness works (a known-good solution must compile and pass), not as an experimental condition. HumanEval-X uses different C++ signatures from MultiPL-E (e.g., `int` / `vector<int>` vs. `long` / `std::vector<long>`), so each solution is adapted to the MultiPL-E signature where this can be done mechanically. HumanEval-X covers HumanEval only. For MBPP tasks, and for any HumanEval task that cannot be adapted, tasks that fail in *every* condition are inspected manually for harness errors.
* **Contamination:** See Section 7. If time permits, a smaller set of recent problems (e.g., from LiveCodeBench) will be added as a contamination check.

### 4.2 Translation Conditions
1. **Condition 0 (Baseline - Direct Generation):** Prompt $\rightarrow$ Direct C++ Code generation via Code LLM.
2. **Condition A (Deterministic Pipeline):** Prompt $\rightarrow$ Python Code (LLM) $\rightarrow$ **py2many** $\rightarrow$ C++ Code.
   * **Condition A′ (Sanity Check):** The same Python code $\rightarrow$ **Shed Skin** $\rightarrow$ C++ Code. Runs only on tasks whose Python falls within Shed Skin's supported subset. It is reported separately to show whether Condition A's results reflect rule-based transpilation in general or py2many specifically.
3. **Condition B (Neural Pipeline):** Prompt $\rightarrow$ Python Code (LLM) $\rightarrow$ LLM Transpilation Prompt $\rightarrow$ C++ Code.

**Oracle Conditions (Branch 3; Translation in Isolation):** A separate run in which the same translators receive the dataset's reference Python solutions instead of LLM output. No LLM is involved in producing the input. This separates translation quality from stage-1 generation quality. Comparing each translator's oracle result with its result on LLM-generated Python (e.g., A-oracle vs. A) also shows how much the source of the Python input affects that translator. The oracle input is identical across translators and across both models, and it covers every task.
* **A-oracle:** Reference Python $\rightarrow$ py2many $\rightarrow$ C++ Code.
* **A′-oracle:** Reference Python $\rightarrow$ Shed Skin $\rightarrow$ C++ Code (supported subset only).
* **B-oracle:** Reference Python $\rightarrow$ LLM Transpilation Prompt (same prompt as Condition B) $\rightarrow$ C++ Code.

Condition 0 has no oracle counterpart because it has no Python stage.

Conditions A, A′ and B all use the **same** stage-1 Python output for each task, and the oracle conditions all use the same reference Python. Within each group, differences come only from the translation step. When a transpiler rejects input because it falls outside the supported Python subset, the task is recorded as an **Unsupported Construct** failure, not as a crash of the evaluation pipeline.

### 4.3 Type Annotation Pre-processing
py2many relies on Python type hints, and MBPP reference solutions are unannotated. Before translation, **every** Python input is annotated with **RightTyper**: both the reference Python (oracle conditions) and the LLM-generated Python (Conditions A, A′, B). RightTyper is a hybrid tool that observes types at runtime and refines them with static analysis (Python 3.12+).
* **Procedure:** Each Python solution is run under RightTyper against its task's Python tests, and the inferred argument and return annotations are written into the source. If a stage-1 solution crashes before the function is called, it is passed on without annotations.
* **Same input for every translator:** The annotated Python is given to *all* translators, including the LLM in Conditions B and B-oracle. No translator receives type information the others lack.
* **Recorded Data:** Whether annotation succeeded, and any functions left unannotated, are recorded per task.
* **Limitations:** Inferred types reflect only the values the tests exercise (e.g., `list[int]` where floats would also be valid). Using the tests to infer types leaks a small amount of test information (types, not values) into the pipeline. Both are discussed in Section 7.

### 4.4 Models & Tools
* **Models:** Two open-weight models from the same family, so model size is the only variable that changes:
  * **Qwen2.5-Coder-14B-Instruct**, 4-bit GGUF quantization (Q4_K_M).
  * **Qwen2.5-Coder-7B-Instruct**, 8-bit GGUF quantization (Q8_0).
  * **Rationale:** Open weights are chosen for reproducibility: pinned versions and local inference. Mid-sized models also avoid a ceiling effect, because frontier-scale models come close to maxing out HumanEval/MBPP, which would leave little room for differences between conditions. Neither model produces separate reasoning ("thinking") tokens, so token counts are directly comparable across conditions. Within each model, the same model is used for every LLM stage of every condition.
  * **Inference:** Local inference via llama.cpp (or Ollama) on a single RTX 3080 with 32 GB of system RAM. The 7B model fits entirely in GPU memory; the 14B model may need partial CPU offload. Exact model revisions, quantization files, and inference-engine versions are pinned and reported.
  * **Token Accounting:** Prompt and completion token counts come from the inference engine's usage statistics (each model's own tokenizer).
  * **Optional Extension:** If time permits, a larger open-weight model (e.g., a DeepSeek-V4-class model) is run on the university cluster to test whether findings hold at a larger scale.
* **Deterministic Tools:**
  * **py2many** (MIT; primary). Its C++ target is described by the project as production-ready. It historically supported C++14, but C++17 or later is required for its advanced features. py2many relies on Python type hints, which are supplied by the pre-processing step in Section 4.3.
  * **Shed Skin** (GPLv3; sanity check; **provisional**). Uses whole-program type inference on implicitly statically typed Python 3, but supports only a restricted subset: no nested functions or variable arguments, and about 25 standard-library modules.
    * **Integration challenges:** Shed Skin generates code against its own C++ runtime (its own list and string classes, `None` as a null pointer) rather than standard-library types. It requires the Boehm garbage collector and PCRE2, and the garbage collector is known to conflict with AddressSanitizer. Its type inference is expected to need call sites for the target function, which would mean adding a small driver built from the test inputs (to be confirmed in the pilot).
    * **Evaluation approach (default):** build the output as a Python extension module and run the task's Python tests against it. This avoids a C++ adapter for Shed Skin's runtime types, but it uses a different harness from the other conditions; the test cases are the same, since MultiPL-E's C++ tests are translations of the Python tests. The alternative, a C++ adapter with the C++ tests, is used only if the pilot shows it is practical.
    * **Drop criterion:** Shed Skin is removed from the study (Conditions A′ and A′-oracle) if integration is not working by the end of the pilot (Week 3). If dropped, it is reported as a tool that was considered and excluded, with the reasons, and RQ1's rule-based findings are scoped to py2many.
  * There is no mature, maintained open-source Python-to-Java *source* transpiler. This is why C++ was chosen as the target: it is verbose relative to Python and has existing tools.
  * **RightTyper** (type annotation; see Section 4.3).
  * Tool versions will be pinned and reported.
* **Interface Adapters:** Transpiler output may use different types from the ones the test harness expects (e.g., py2many maps Python `int` to 32-bit `int` and passes containers by reference, `std::vector<int>&`, while MultiPL-E's signatures use 64-bit `long` and `std::vector<long>`). A thin, per-tool wrapper converts the arguments, calls the generated function, and converts the result back. Each adapter is fixed in advance and applied identically to every task, and it never alters the generated function bodies.
  * **Faithful conversion:** adapters convert values exactly as C++ would and never widen the tool's chosen types. If a test value does not fit a tool's type (e.g., a 64-bit value passed to py2many's 32-bit `int`), the resulting failure is counted against the tool (Integer Overflow, Section 6), not treated as a harness error.
* **Execution Sandbox:** Isolated Docker containers running GCC/Clang. All conditions are compiled with the same flags under **C++17**, which py2many needs for its advanced features. Using one standard keeps any compiler-version effects equal across conditions. Tests are run with AddressSanitizer and UndefinedBehaviorSanitizer enabled and a per-test timeout.
  * **Common flags (all conditions):** `g++ -std=c++17 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer -Wall -Wextra`. Warnings are recorded but never cause a failure.
  * **Tool-specific additions:** only what a tool's output needs to build, e.g., the include path for py2many's runtime dependency `cppitertools` (a header-only library installed in the sandbox image).
* **Static Metrics Scope:** Complexity and lint metrics are measured on the **target function only**, located by name in `lizard`'s per-function output, so tool boilerplate does not inflate them. Helper functions written by the model or tool are measured and reported separately.

### 4.5 Sampling & Statistical Analysis
* **Decoding:** Greedy decoding (temperature 0) for the primary `pass@1` results. If compute allows, $n$ samples per task are drawn at a fixed temperature and `pass@k` is reported using the standard unbiased estimator (Chen et al., 2021).
* **Reproducibility:** GPU inference is not guaranteed to be bit-for-bit deterministic even at temperature 0. The pipeline addresses this in two ways:
  * **Committed outputs are the record of the experiment.** Every raw model response, extracted program, and evaluation result is committed, so all reported numbers can be recomputed exactly from the stored outputs without regenerating anything.
  * **Generation is made as deterministic as practical:** a fixed seed, one request at a time with a fixed batch size, and the same GPU, model files, and inference-engine version for the entire run.
  * Regenerating the outputs from scratch may produce small differences, and this is stated as a limitation. If time permits, a random sample of generations is rerun and agreement is reported, both as identical outputs and as identical pass/fail results.
* **Significance Testing:** All conditions run on the same tasks, so outcomes are paired binary results. Pairwise differences between conditions are tested with **McNemar's test**, and an omnibus comparison across all conditions uses **Cochran's Q**, with Holm correction for multiple comparisons. Pass rates are reported with 95% Wilson confidence intervals. Condition A′ is compared against Condition A only on the subset of tasks Shed Skin supports.
* **Primary Comparisons:**
  * **RQ1:** A-oracle vs. B-oracle. This is the cleanest comparison of rule-based and neural translation, with input identical and known to be correct. A vs. B gives the same comparison on realistic, LLM-generated input.
  * **RQ2:** A and B vs. Condition 0, interpreted using the stage-1 outcome breakdown (Section 5).
  * All analyses are run separately for each model (7B, 14B).

### 4.6 Pilot Study
Before the main run, every condition is run on a small, fixed random sample of tasks to check that the pipeline works. The pilot checks:
* Every reference solution passes its Python tests (selection criterion b).
* HumanEval-X solutions pass the C++ harness (harness validation).
* Interface adapters work for py2many and Shed Skin output.
* Shed Skin integration: whether a call-site driver is needed, and whether the extension-module evaluation works. If not, Shed Skin is dropped (Section 4.4).
* Code-extraction failure rate from LLM responses.
* Transpiler support rate on stage-1 Python (if very low, the stage-1 prompt is revisited).

Acceptance thresholds for these checks are set after reviewing the pilot data and **before** the main run. Any change made because of the pilot (prompts, extraction rules, adapters) is documented, and the main run starts from a frozen configuration. Pilot tasks are part of the full task set, so pilot-driven tuning is reported as a threat to validity.

### 4.7 Prompt Design
Templates are versioned in `prompts/`. All LLM calls are zero-shot, use the model's own chat template, and share one system prompt asking for exactly one fenced code block. Few-shot examples are avoided because they would add another variable and inflate token counts (RQ3).
* **Condition 0 and stage 1 are parallel.** The instruction text is identical apart from the language, and the inputs are MultiPL-E's C++ and typed-Python prompts for the same problem. MultiPL-E's machine-translated C++ examples are harder to read than the Python originals (e.g., `(std::vector<float>({(float)1.0f, ...}))` vs. `[1.0, ...]`). This is a small handicap for Condition 0 and is reported, not corrected, to avoid editing benchmark prompts.
* **Pure translation in Conditions B and B-oracle.** Before translation, the Python is normalized by parsing it into an AST and regenerating the source:
  * Docstrings and comments are stripped.
  * `if __name__ == "__main__":` blocks and top-level statements other than imports, function/class definitions, and constant assignments (e.g., stray test calls or prints) are removed.
  * The same normalized Python is given to **every** translator (py2many, Shed Skin, LLM), so the input stays identical. The LLM translator therefore cannot read the problem description and re-solve the task; its only source for the behavior is the code.
  * Normalization prepares the input; it does not rescue failures. It is applied in both scoring tracks (Section 4.8), every removal is logged, and the stage-1 Python pass rate is measured on the raw, un-normalized output.
* **Target signature supplied to the LLM translator.** The translation prompt includes the exact C++ signature the test harness calls (from MultiPL-E). The signature specifies only the interface, not the problem. py2many and Shed Skin do not receive it; their type differences are handled by the fixed interface adapters (Section 4.4). This asymmetry is reported.
* **Faithfulness instruction.** The translation prompt asks for C++ that behaves exactly like the Python for every input, not for a correct solution. Any bug fix by the translator is therefore a deviation from the instructions, captured as Silent Repair.
* **Output contract.** Every prompt asks for the complete function (signature and body), with no `main()`, tests, or example usage. Responses that break this contract are handled by the extraction rules (Section 4.8).

### 4.8 Code Extraction, Assembly & Compilation
**Extraction rules (LLM responses).** These are fixed before the main run. Each failure is recorded with a reason code.
1. **No fenced code block:** extraction failure.
2. **Multiple code blocks:** the block that defines the target function (matched by name) is used. If no block defines it, this is an extraction failure.
3. **A `main()` function in the output:** failure, recorded as "extra main" (it would conflict with the harness's `main()`).
4. **Helper functions, structs, and constants:** kept, since they are legitimate parts of a solution.
5. **Target function inside a class or namespace:** Signature/Interface Mismatch, because the harness calls a free function.
6. **`using namespace std;`, missing `std::` prefixes, and similar:** left exactly as generated. The code either compiles or it does not.

**Assembly.** Each C++ output is assembled into one translation unit: the generated code (including any `#include` lines the model or tool produced) **first**, followed by the test harness with its own includes. Because of this order, the harness's includes cannot satisfy the generated code.

**Scoring tracks.** Every output is scored twice:
* **Track 1, As-Generated (primary):** the extraction rules above are applied literally, and the assembled file is compiled and tested as-is. Any format violation (no fence, extra `main()`, missing include, class/namespace wrapper) is a failure.
* **Track 2, Post-Processed (secondary):** outputs that failed Track 1 for a *format* reason receive a fixed, ordered set of mechanical repairs, then are recompiled and retested:

| # | Repair | Addresses |
| :--- | :--- | :--- |
| R1 | No fenced block: use the entire response as code | Extraction rule 1 |
| R2 | Remove the model's `main()` | Extraction rule 3 |
| R3 | Prepend `#include <bits/stdc++.h>` | Missing headers; the missing header names are taken from the compiler's "did you forget to `#include`" diagnostics |
| R4 | Function in a namespace: add a `using ns::func;` declaration | Extraction rule 5 (namespace) |
| R5 | Static class method: add a free function that forwards to it | Extraction rule 5 (static method) |

* Repairs never change semantics. Non-static class methods, wrong function names, and wrong parameter or return types are **not** repaired.
* Repairs are applied identically to every condition, including transpiler output, and every applied repair is logged per task.
* The gap between the two tracks measures how much each condition loses purely to output-format problems rather than to incorrect logic.

---

## 5. Metrics & Evaluation Criteria

| Metric Category | Metric Name | Description / Formula |
| :--- | :--- | :--- |
| **Compilation** | Compilation Rate (CR) | $\frac{\text{Successfully Compiled C++ Files}}{\text{Total Tasks}} \times 100\%$ |
| **Correctness** | Functional Pass@1 (primary) | $\frac{\text{Tasks Whose As-Generated C++ Output Passes 100\% of Tests}}{\text{Total Tasks}} \times 100\%$ (Track 1, Section 4.8). An extraction failure, non-compiling output, timeout, or sanitizer error counts as a failure. |
| **Correctness** | Post-Processed Pass@1 | As above, but scored on Track 2 (after mechanical format repairs R1–R5). |
| **Format Compliance** | Format Gap & Repair Rates | Post-processed minus as-generated pass@1 per condition, plus the share of tasks that needed each repair (R1–R5), per condition. |
| **Coverage** | Transpiler Support Rate | Share of tasks whose Python each transpiler accepts without an unsupported-construct error, reported separately for reference Python (oracle) and LLM-generated Python. |
| **Intermediate Correctness** | Stage-1 Python Pass Rate | $\frac{\text{Tasks Whose LLM-Generated Python Passes 100\% of Python Tests}}{\text{Total Tasks}} \times 100\%$ |
| **Error Attribution** | Stage-1 Outcome Breakdown | For each pipeline condition (A, A′, B), every task is placed in one of four cells: **Success** (Python ✓, C++ ✓), **Translation Error** (Python ✓, C++ ✗), **Generation Error** (Python ✗, C++ ✗), or **Repair** (Python ✗, C++ ✓; the translator fixed a bug, possible only with the LLM translator). |
| **Token Cost** | Total Token Cost ($T_{total}$), per condition | **Cond. 0:** $T_{prompt} + T_{completion\_cpp}$ <br> **Cond. A / A′:** $T_{prompt} + T_{completion\_python}$ (transpilation costs no tokens) <br> **Cond. B:** $T_{prompt} + T_{completion\_python} + T_{prompt\_translate} + T_{completion\_cpp}$ |
| **Computational Cost** | Wall-Clock Time per Stage | Wall-clock time per task for each stage (LLM generation, RightTyper annotation, transpilation, compilation, test execution), summed per condition. This captures costs that token counts miss (e.g., Condition A's transpilation uses no tokens but is not free). Measured on the fixed hardware described in Section 4.4. |
| **Cost Efficiency** | Tokens per Correct Solution | $\frac{\sum T_{total}}{\text{Number of Tasks Passing}}$, combining cost (RQ3) with correctness (RQ1/RQ2) |
| **Code Quality** | Cyclomatic Complexity & Lint Warnings | Cyclomatic complexity via `lizard`; warning counts via `clang-tidy`. |
| **Reliability** | Compile Error Breakdown | Share of compiler failures that are syntax errors, type errors, missing includes, or undeclared identifiers (e.g., hallucinated APIs), classified from compiler diagnostics. |

---

## 6. Qualitative Error Taxonomy

Failures will be categorized systematically across both methods:

### Deterministic Failure Modes:
1. **Type Inference Collapse:** Failure to infer static types from dynamic Python variables (missing or ambiguous type hints for py2many; inference failure for Shed Skin).
2. **Unsupported Construct:** The transpiler rejects valid Python outside its supported subset (e.g., nested functions, `*args`, unsupported standard-library modules).
3. **Unmapped Library Equivalence:** Inability to map standard library functions (e.g., Python slicing, `str` methods, `itertools`) to C++ equivalents.
4. **Runtime/Interface Incompatibility:** Generated code depends on tool-specific runtime types or headers that conflict with the test harness.

### Neural / ML Failure Modes:
1. **API Hallucination:** Generating non-existent C++ functions or methods.
2. **Missing Include:** Using standard-library features without the required `#include`. This is detected by repair R3 (Section 4.8) and recorded separately from hallucination, because the API exists and only the header is missing.
3. **Signature/Interface Mismatch:** Output does not match the required function signature (wrong name, parameter types, or return type), so the test harness cannot call it.
4. **Semantic Drift:** The translation compiles but changes behavior beyond simple numeric differences (e.g., dropping edge cases or rewriting the algorithm).
5. **Memory & Undefined Behavior:** Out-of-bounds access, dangling references, or uninitialized values, detected by sanitizers.
6. **Unfaithful Translation (Silent Repair):** The translation's behavior departs from its Python input. When the input was buggy and the C++ passes, this improves correctness while failing as a faithful translation. It is identified from the Repair cell of the stage-1 outcome breakdown.

### Shared Failure Modes (both methods):
1. **Numeric Semantics Mismatch:** Python floor division (`//`) and modulo (`%`) round toward negative infinity, while C++'s `/` and `%` truncate toward zero.
2. **Integer Overflow:** Python integers have unlimited size; C++ `int`/`long long` overflow (signed overflow is undefined behavior).
3. **Collection & String Semantics:** Negative indexing, slicing, value vs. reference semantics (copies vs. references to containers), and Unicode vs. byte strings.

### Coding Procedure:
Failures are first classified automatically where possible (unsupported construct vs. compile vs. runtime vs. sanitizer vs. assertion failure, compiler diagnostic category). The remaining failures are manually coded against the taxonomy above. A random sample of at least 20% will be coded independently by a second rater, and inter-rater agreement will be reported as Cohen's $\kappa$. New categories that come up during coding will be added and documented.

---

## 7. Threats to Validity

* **Data Contamination:** HumanEval and MBPP, and possibly their reference solutions and C++ translations, are probably in the models' training data. The Qwen2.5-Coder technical report describes decontamination against these benchmarks, but leakage cannot be ruled out. Memorization may especially favor B-oracle and Condition 0.
* **Reference Solution Style:** Oracle results reflect human-written benchmark Python, which is sometimes unidiomatic (especially MBPP). This is not necessarily representative of real-world input.
* **Test-Derived Type Annotations:** RightTyper infers types from test runs, so annotations may be narrower than the true types, and a small amount of test information (types only) enters the pipeline. This applies equally to all translators.
* **Tool Scope:** Results for the rule-based method reflect py2many and Shed Skin specifically. Condition A′ is included to check how far the results generalize.
* **Shed Skin Harness Difference:** If Shed Skin is evaluated as an extension module (Section 4.4), its C++ is tested through Python tests rather than the C++ harness, without sanitizers. Bugs in Shed Skin's own Python-to-C++ glue code count against Shed Skin, whereas py2many's interface layer is the study's own adapter.
* **Model Scope & Quantization:** Results reflect two quantized models from a single family. Quantization may lower output quality compared with full-precision weights.
* **Test Adequacy:** MBPP tasks have only three tests each, so an incorrect solution can sometimes pass. This inflates pass rates for every condition; stricter test suites (e.g., EvalPlus MBPP+) could be used to check this.
* **Benchmark Scope:** Algorithmic, single-function problems do not reflect migrating a multi-file project.

---

## 8. Timeline & Milestones

* **Week 1:** Dataset curation from MultiPL-E, containerization setup (compilers, sanitizers, py2many, Shed Skin, RightTyper), evaluation harness.
* **Week 2-3:** RightTyper annotation step, py2many and Shed Skin integration, interface adapters, and baseline LLM prompts; pilot run on a small task sample, including the oracle conditions.
* **Week 4-5:** Execution of all conditions, collecting token and pass rate data.
* **Week 6-7:** Failure mode analysis, error taxonomy classification, statistical analysis.
* **Week 8:** Final write-up; buffer for overruns from earlier phases.

---

## 9. Open Items (Detail Still Needed)

Decisions and details not yet settled. Each should be resolved, and this list updated, before the main run.

### Analysis & Reporting
* **Effect sizes:** report odds ratios (from McNemar discordant pairs) alongside p-values (Section 4.5).
* **Per-benchmark reporting:** confirm that HumanEval and MBPP are reported separately as well as combined.
* **Hypotheses:** write down expected outcomes for each RQ (e.g., "B-oracle > A-oracle") before the main run, so the analysis is not fitted to the results.

### Failure Coding (Section 6)
* **Sampling plan:** with roughly 500 tasks, failures may number in the thousands. Decide how many failures per condition are coded manually (e.g., a stratified random sample) and how the 20% second-rater sample is drawn.
* **Second rater:** identify who will act as the second rater.
* **Codebook:** fill in definitions and examples in `taxonomy/codebook.md`.

### Dataset Stage (Section 4.1)
* **Selection criterion (c), exact rule:** proposed to exclude tasks whose MultiPL-E C++ signature uses `std::any` or `std::optional` (about 41 tasks), and keep `std::tuple` and `std::map`. To be confirmed.
* **Prompt cleanup:** MultiPL-E's C++ prompts replace "python" with "cpp", producing "cppthon" in 133 prompts. Proposed fix: a documented, uniform text correction.
* **MBPP reference solutions:** proposed to take the type-annotated signature from MultiPL-E's `mbpp-typed` files and keep the MBPP `code` body. To be confirmed.
* **HumanEval-X adaptation rules:** define how HumanEval-X solutions are mechanically adapted to MultiPL-E signatures (e.g., `int` → `long`), and which tasks cannot be adapted.

### Pilot (Section 4.6)
* **Pilot sample size** and how the sample is drawn.
* **Acceptance thresholds** for each pilot check (set after reviewing pilot data).
* **Timeouts and resource limits:** confirm the values in `configs/experiment.yaml`.

### Tools & Integration (Section 4.4)
* **Shed Skin:** evaluation approach (extension module vs. C++ adapter), whether a call-site driver is needed, and the keep/drop decision by the end of Week 3.
* **RightTyper compatibility:** confirm that py2many and Shed Skin accept the annotation style RightTyper produces on Python 3.12.
* **py2many runtime:** confirm whether py2many's C++ output needs runtime headers beyond `cppitertools`.
* **Stage-1 Python extraction:** confirm that the C++ extraction rules (Section 4.8: no fence, multiple blocks) apply in the same way to stage-1 Python responses.

### Pinning & Environment
* **Versions to pin:** model files and revisions, llama.cpp version, sandbox base-image digest, apt packages, py2many, Shed Skin, RightTyper, lizard, and the `cppitertools` commit.
* **Hardware:** confirm the RTX 3080 variant (10 GB or 12 GB), which determines whether the 14B model needs partial CPU offload.
* **llama.cpp server settings:** context length, batch size, and slot count (one request at a time).

### Schedule & Deliverables (Section 8)
* **Course deliverables:** confirm the required report format, page limit, presentation, and code artifact for CSCI680.
* **Calendar dates:** map the 8-week timeline to actual dates, including the Week 3 pilot checkpoint.

### Optional Extensions (if time permits)
* Larger model on the university cluster (Section 4.4).
* Contamination check on recent problems, e.g., LiveCodeBench (Section 4.1).
* `pass@k` with multiple samples (Section 4.5).
* Reproducibility rerun of a sample of generations (Section 4.5).
* Stricter test suites, e.g., EvalPlus MBPP+ (Section 7).
