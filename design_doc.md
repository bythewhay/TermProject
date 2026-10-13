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
  * **Shed Skin** (GPLv3; sanity check). Uses whole-program type inference on implicitly statically typed Python 3, but supports only a restricted subset: no nested functions or variable arguments, and about 25 standard-library modules.
  * There is no mature, maintained open-source Python-to-Java *source* transpiler. This is why C++ was chosen as the target: it is verbose relative to Python and has existing tools.
  * **RightTyper** (type annotation; see Section 4.3).
  * Tool versions will be pinned and reported.
* **Interface Adapters:** Transpiler output may use tool-specific types (e.g., Shed Skin's runtime list and integer types) instead of the standard library types the test harness expects. A thin, per-tool adapter maps between them. Each adapter is fixed in advance and applied identically to every task. It never alters the generated function bodies.
* **Execution Sandbox:** Isolated Docker containers running GCC/Clang. All conditions are compiled with the same flags under **C++17**, which py2many needs for its advanced features. Using one standard keeps any compiler-version effects equal across conditions. Tests are run with AddressSanitizer and UndefinedBehaviorSanitizer enabled and a per-test timeout.

### 4.5 Sampling & Statistical Analysis
* **Decoding:** Greedy decoding (temperature 0) for the primary `pass@1` results. If compute allows, $n$ samples per task are drawn at a fixed temperature and `pass@k` is reported using the standard unbiased estimator (Chen et al., 2021).
* **Significance Testing:** All conditions run on the same tasks, so outcomes are paired binary results. Pairwise differences between conditions are tested with **McNemar's test**, and an omnibus comparison across all conditions uses **Cochran's Q**, with Holm correction for multiple comparisons. Pass rates are reported with 95% Wilson confidence intervals. Condition A′ is compared against Condition A only on the subset of tasks Shed Skin supports.
* **Primary Comparisons:**
  * **RQ1:** A-oracle vs. B-oracle. This is the cleanest comparison of rule-based and neural translation, with input identical and known to be correct. A vs. B gives the same comparison on realistic, LLM-generated input.
  * **RQ2:** A and B vs. Condition 0, interpreted using the stage-1 outcome breakdown (Section 5).
  * All analyses are run separately for each model (7B, 14B).

---

## 5. Metrics & Evaluation Criteria

| Metric Category | Metric Name | Description / Formula |
| :--- | :--- | :--- |
| **Compilation** | Compilation Rate (CR) | $\frac{\text{Successfully Compiled C++ Files}}{\text{Total Tasks}} \times 100\%$ |
| **Correctness** | Functional Pass@1 | $\frac{\text{Tasks Whose C++ Output Passes 100\% of Tests}}{\text{Total Tasks}} \times 100\%$ (a non-compiling output, timeout, or sanitizer error counts as a failure) |
| **Coverage** | Transpiler Support Rate | Share of tasks whose Python each transpiler accepts without an unsupported-construct error, reported separately for reference Python (oracle) and LLM-generated Python. |
| **Intermediate Correctness** | Stage-1 Python Pass Rate | $\frac{\text{Tasks Whose LLM-Generated Python Passes 100\% of Python Tests}}{\text{Total Tasks}} \times 100\%$ |
| **Error Attribution** | Stage-1 Outcome Breakdown | For each pipeline condition (A, A′, B), every task is placed in one of four cells: **Success** (Python ✓, C++ ✓), **Translation Error** (Python ✓, C++ ✗), **Generation Error** (Python ✗, C++ ✗), or **Repair** (Python ✗, C++ ✓; the translator fixed a bug, possible only with the LLM translator). |
| **Token Cost** | Total Token Cost ($T_{total}$), per condition | **Cond. 0:** $T_{prompt} + T_{completion\_cpp}$ <br> **Cond. A / A′:** $T_{prompt} + T_{completion\_python}$ (transpilation costs no tokens) <br> **Cond. B:** $T_{prompt} + T_{completion\_python} + T_{prompt\_translate} + T_{completion\_cpp}$ |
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
1. **API Hallucination:** Generating non-existent C++ functions or methods, or using standard-library features without the required `#include`.
2. **Signature/Interface Mismatch:** Output does not match the required function signature (wrong name, parameter types, or return type), so the test harness cannot call it.
3. **Semantic Drift:** The translation compiles but changes behavior beyond simple numeric differences (e.g., dropping edge cases or rewriting the algorithm).
4. **Memory & Undefined Behavior:** Out-of-bounds access, dangling references, or uninitialized values, detected by sanitizers.
5. **Unfaithful Translation (Silent Repair):** The translation's behavior departs from its Python input. When the input was buggy and the C++ passes, this improves correctness while failing as a faithful translation. It is identified from the Repair cell of the stage-1 outcome breakdown.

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
