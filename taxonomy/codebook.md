# Failure Taxonomy Codebook

> **Obsolete.** The cost-focused design replaced manual failure coding with automatic classification by failure step and the Python-draft detector (design doc §14). Nothing in the pipeline reads this file. It is kept only as a record of the earlier design. Hand labels for the detector go in `taxonomy/detector/`.

Definitions used for manual coding (see design_doc.md, Section 6). Each failure gets exactly one primary code.

| Code | Category | Definition | Example |
| :--- | :--- | :--- | :--- |
| D-TYPE | Type Inference Collapse | TODO | TODO |
| D-UNSUP | Unsupported Construct | TODO | TODO |
| D-LIB | Unmapped Library Equivalence | TODO | TODO |
| D-IFACE | Runtime/Interface Incompatibility | TODO | TODO |
| N-HALL | API Hallucination | TODO | TODO |
| N-INCL | Missing Include | TODO | TODO |
| N-SIG | Signature/Interface Mismatch | TODO | TODO |
| N-DRIFT | Semantic Drift | TODO | TODO |
| N-UB | Memory & Undefined Behavior | TODO | TODO |
| N-REPAIR | Unfaithful Translation (Silent Repair) | TODO | TODO |
| S-NUM | Numeric Semantics Mismatch | TODO | TODO |
| S-OVF | Integer Overflow | TODO | TODO |
| S-COLL | Collection & String Semantics | TODO | TODO |

## Coding sheet columns (rater1.csv / rater2.csv)
`run_id, model, condition, task_id, code, notes`
