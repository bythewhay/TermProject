# Sources to Check: Overlap Review

Literature check for the CSCI680 proposal *Deterministic vs. Neural Transpilation*, run 21 Oct 2026.

**Priority:** **Cite** = cited in `proposal_revisions.tex`; read before submitting. **Read** = possible overlap; decide whether to cite. **Background** = context only.

**Checked:** what I confirmed from the paper's full text or abstract. Anything marked *abstract only* or *unverified* needs your own read.

## 1. Rule-based vs. neural translation (RQ1)

| Priority | Source | Why it matters | Checked |
|---|---|---|---|
| Cite | [Pan et al., *Lost in Translation*, ICSE 2024](https://arxiv.org/html/2308.03109v3) | Already ref [1]. **Section 5 and Table 5** compare GPT-4 with C2Rust (95.0% vs. 61.0%), CxGo (62.3% vs. 72.5%) and JavaToCSharp (0%) on CodeNet. This is the precedent your RQ1 most needs to address. | Full text |
| Cite | [Rozière et al., *TransCoder*, NeurIPS 2020](https://arxiv.org/pdf/2006.03511) | Already ref [7]. Beats j2py on Java→Python (68.7% vs. 38.3%) and a commercial C++→Java converter (74.8% vs. 61.0%). | Search summary |
| Cite | [Wang et al., *DuoGlot: User-Customizable Transpilation of Scripting Languages*, OOPSLA 2023](https://ar5iv.labs.arxiv.org/html/2301.11220) | **The closest existing comparison with a Python source.** On Python→JavaScript (GeeksforGeeks), DuoGlot scores 90%, Transcrypt 76%, Codex 74% (with typos fixed) and 35% (unmodified), Javascripthon 43%, py2js 21%. It also cites TransCoder at 79% on Python→C++. Python→JS goes dynamic→dynamic, so your dynamic→static claim still holds. | Full text, Tables 1 and 3 |
| Cite | [Guizzo et al., *Mutation Analysis for Evaluating Code Translation*, EMSE 2024](https://link.springer.com/article/10.1007/s10664-023-10385-w) | Translates mutants (deliberately buggy programs) with j2py (rule-based) and TransCoder (neural). Each fails on about 70% of mutants. **Closest prior work to your "silent repair" measure.** Check whether it separates "reverted the bug" from other divergence. I don't think it does, but I didn't confirm. | Abstract only |
| Read | [Wang et al., *Program Skeletons for Automated Program Translation* (Skel), PLDI 2025](https://arxiv.org/abs/2504.07483) | Same group as DuoGlot. A hybrid for Python→JS that translates the program outline mechanically and synthesizes the fragments. Translated 95% of fragments in 9 real programs. The abstract doesn't say whether the synthesizers are LLMs. | Abstract only |
| Cite | [Nitin et al., *C2SaferRust*, 2025](https://arxiv.org/abs/2501.14257) | Represents the C→Rust hybrid line: C2Rust output refined by an LLM. | Abstract only |
| Background | [EvoC2Rust, 2025](https://arxiv.org/pdf/2508.04295) and [*Integrating Rules and Semantics for LLM-Based C-to-Rust Translation*, ICSME 2025](https://arxiv.org/pdf/2508.06926) | More C→Rust hybrids. Useful only if a reviewer asks about hybrids. | Search summary |
| Cite | [Fan et al., *An Extensive Empirical Study on Code Translation Techniques*, 2026](https://arxiv.org/html/2608.20776) | Compares 11 learning- and LLM-based techniques, including Python→C++ on G-TransEval, TransCoder-Uni and ClassEval-T. Static semantic errors are the most common failure (49%). It names Sharpen, C2Rust, CxGo, DuoGlot and MetaLift **but doesn't run them**. | Full text |
| Background | [Freitas et al., *Comparative Review of Source-to-Source Transpilers*, SLATE 2025](https://drops.dagstuhl.de/storage/01oasics/oasics-vol135-slate2025/html/OASIcs.SLATE.2025.11/OASIcs.SLATE.2025.11.html) | Benchmarks 9 transpilers on toy snippets. No Python→C++ tools, no LLMs. | Full text |

## 2. Python first, then translate (RQ2)

| Priority | Source | Why it matters | Checked |
|---|---|---|---|
| Cite | [Moumoula et al., *XL-CoGen: Multi-Agent Strategies for Bridging Programming Language Gaps*, arXiv Sep 2025, v2 Oct 2026](https://arxiv.org/html/2509.19918) | **Closest overlap with RQ2.** When direct generation fails, it generates and tests in a bridge language, then has an LLM translate to the target, followed by a repair stage. Uses GPT-4.1-mini, DeepSeek-V3.2 and Gemini-2.5-pro on MBPP and LeetCode. It reports no token cost and evaluates no transpilers. **To do:** the paper says 17 languages but only 14 are named in the text. Check the heatmap for C++. | Full text, first 100k characters |
| Cite | [Mora et al., *SPEAC*, NeurIPS 2024](https://arxiv.org/html/2406.03636v4) | The LLM writes in a Python-like intermediate language, which a deterministic compiler lowers to UCLID5. This is your A branch's idea applied to a niche target. | Abstract and summaries |
| Cite | [Bhatia et al., *Verified Code Transpilation with LLMs* (LLMLift), NeurIPS 2024](https://arxiv.org/pdf/2406.03003) | Python serves as the IR because it is common in training data; rewrite rules then lower it to DSLs. | Abstract |
| Cite | [Tao et al., *Unraveling the Potential of LLMs in Code Translation* (PolyHumanEval), 2024](https://arxiv.org/abs/2410.09812) | **Counter-hypothesis for RQ2:** LLMs translate *out of* Python worse than into it. Go works well as an intermediate language. | Abstract |
| Cite | [Tang et al., *Explain-then-Translate* (MultiPL-C2C), Findings of EMNLP 2023](https://arxiv.org/html/2311.07070) | **Same tasks as your oracle branch:** MultiPL-E canonical Python translated into 18 languages, C++ included. GPT-3.5 Python→C++ pass@1 is 76.6% zero-shot and 84.3% four-shot. A ready reference point for B-oracle. The released canonical solutions may also help validate your harness. | Full text, Table 1 |
| Cite | [Saha et al., *Specification-Driven Code Translation*, 2024/2026](https://arxiv.org/abs/2412.04590) | A natural-language spec as the intermediate step gave no gain on its own. | Abstract |
| Cite | [Cassano et al., *MultiPL-T*, OOPSLA 2024](https://arxiv.org/abs/2308.09895) | Translates Python into low-resource languages, but for training data, not at inference time. | Abstract |
| Cite | [Twist et al., *A Study of LLMs' Preferences for Libraries and Programming Languages* (formerly "LLMs Love Python"), Findings of ACL 2026](https://arxiv.org/abs/2503.17181) | Motivation: LLMs choose Python for 90–97% of language-agnostic benchmark tasks. | Abstract |
| Read | *llm4py2rs: LLM-Driven Python-to-Rust Translation…*, ICISSP 2026 ([PDF](https://www.scitepress.org/Papers/2026/143830/143830.pdf)) | A two-stage LLM pipeline, Python→C→Rust. A search snippet says direct Python→Rust costs about 1.8× as much. It is another "intermediate language plus cost" result, but the target and domain differ (neural-network code). | **Unverified.** The PDF is password-protected, so the title and authors couldn't be read. |
| Background | [Yun et al., *Beyond Language Boundaries*, FSE 2026](https://arxiv.org/abs/2512.19509) | Programming-language families, with intermediary translation through a "centroid" language. | Abstract |
| Background | [Diera et al., *Rethinking Pivot Programming Languages*, EMNLP 2026](https://arxiv.org/abs/2609.22988) | Argues Python's pivot role reflects its affinity with English, not a central geometric position. A representation analysis, not a pipeline. | Abstract |

## 3. Cost (RQ3)

| Priority | Source | Why it matters | Checked |
|---|---|---|---|
| Cite | [Zhou et al., *SACTOR*, 2025](https://arxiv.org/html/2503.12511) | Reports total tokens per test case for C→Rust (for example, GPT-4o at about 2.6k tokens and DeepSeek-R1 at about 18k). Precedent for reporting tokens. | Full text, Appendix I |
| Cite | [Davis et al., *ParEval-Repo*, 2025](https://arxiv.org/abs/2506.20938) | Treats inference tokens as translation cost and notes that token counts only compare within one tokenizer, which supports your same-family model choice. | Abstract |
| Read | [*The Best Programming Language for Tokenmaxxing*, 2026](https://arxiv.org/pdf/2607.22807) | Coding agents use the fewest tokens writing Python. Supports the RQ3 framing. | Search snippet |
| Background | [*When Many-Shot Prompting Fails*, 2025](https://arxiv.org/pdf/2510.16809) | Cost per translation rises 21× with no matching gain in correctness. | Search snippet |

## 4. Evaluation methodology and failure taxonomy (RQ4)

| Priority | Source | Why it matters | Checked |
|---|---|---|---|
| Cite | [Rabbi et al., *Beyond Translation Accuracy: False Failures in LLM-Based Code Translation*, AIware 2026](https://arxiv.org/html/2605.02195v3) | Harness misconfiguration (missing linker flags, timeouts carried over from the source language) makes correct translations look like failures. **Check your sandbox's timeouts and link flags against their list.** | Full text |
| Background | [Arafat & Nagy, TeTRIS transpiler fuzzing (Utah)](https://par.nsf.gov//servlets/purl/10639405) | Finds bugs in C, Go and Haxe transpilers by fuzzing; a bug-finding tool, not a taxonomy. The only rule-based failure work I found. | Search snippet |
| Background | [*SUT: Active Defects Probing for Transcompiler Models*, 2023](https://arxiv.org/pdf/2310.14209) | Probes neural transcompilers for defects. | Title only |
| Background | [*Kaizen*, 2026](https://arxiv.org/pdf/2607.04058) | Metamorphic testing of LLM-translated HPC code. | Search snippet |

## 5. Tools and references to fix

- **RightTyper now has a paper:** [Pizzorno & Berger, *Getting Python Types Right with RightTyper*, arXiv 2507.16051](https://arxiv.org/abs/2507.16051). Cite it instead of the GitHub repo (ref [15]).
- **Other Python→C++ transpilers a reviewer may raise.** Your HTML summary calls py2many and Shed Skin "the maintained open-source Python → C++ source transpilers." Add one sentence on why each of these is excluded:
  - **Pythran** emits C++ from a numeric Python subset with interface annotations. It may even be usable as a third tool.
  - **Jikka** compiles a restricted Python subset to C++ for competitive programming ([Hackage](https://hackage-origin.haskell.org/package/Jikka-5.0.11.1/candidate)).
  - **A Python→C++ transpiler from a Codeforces blog post**, tested on 500+ Codeforces problems ([Codeforces blog](https://codeforces.com/blog/entry/103733)). The page blocked my fetch. It may be the 11l project's transpiler, but I haven't confirmed that.
  - **Codon, Cython, Nuitka and LPython** compile Python but don't emit C++ source you could test with MultiPL-E's harness.

## 6. Searches that found nothing

These gaps support the novelty claims, though a search can't prove a paper doesn't exist.

- No academic evaluation of **py2many** at all, and none of **Shed Skin** against LLMs.
- No use of **RightTyper** (or any dynamic type inference) to prepare input for translation.
- No study comparing rule-based and neural translation **from a dynamically typed source into a statically typed target**.
- No generate-in-Python-then-**transpile** pipeline for a general-purpose target such as C++.
- No study that isolates **silent repair** of buggy input by an LLM translator. The closest is Guizzo et al. above.
- No cost-per-correct-solution comparison of two-stage pipelines against direct generation.

## 7. Still to do by hand

1. Search Google Scholar and Semantic Scholar for "py2many", "Shed Skin" with "LLM", and "Python to C++" with "transpiler".
2. Check "Cited by" for XL-CoGen, SPEAC, DuoGlot, MBTA and Pan et al. Any 2026 paper citing two or more of them is a likely competitor.
3. Read XL-CoGen's remaining text (heatmap and appendix) for C++ and for any cost figures.
4. Skim the ICSE 2026, FSE 2026, ASE 2026 and AIware 2026 accepted-paper lists for "transpil*" and "intermediate language".
5. Re-run this check just before submission: XL-CoGen v2 appeared on 19 Oct 2026, so this area is moving fast.
