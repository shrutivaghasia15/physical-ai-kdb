# Physical AI kDB vs. PaperQA2 — Evaluation

## 1. Objective and setup

This evaluation compares a structured Physical AI knowledge database (kDB) with PaperQA2 for answering research questions from 31 robotics papers.

Both systems used Claude Sonnet 5.5 through OpenRouter. PaperQA2 retrieved evidence from the paper corpus, while kDB answered from structured DuckLake records linked to annotated PDF evidence.

Four questions tested numerical synthesis, exact experimental conditions, and appropriate refusal when the research corpus lacked supporting evidence.

## 2. Original baseline results

| Question | PaperQA2 | Physical AI kDB |
|---|---|---|
| Q1: OpenVLA-OFT improvements | Correct numerical answer with citations | Correct qualitative explanation, but numerical comparisons missing |
| Q2: RIPT-VLA Original success rate | Correct: 97.5%, page 3 | Incorrect: 85.8%, page 32 |
| Q3: Apple stock price | Correct refusal | Correct refusal |
| Q4: Exact 45-degree rotation success rate | Correct refusal | Correct refusal |

PaperQA2 answered all four questions correctly in the verified baseline. kDB correctly handled Q3 and Q4 but had limitations in numerical completeness and experimental-condition labeling.

## 3. Response-time comparison

| Question | PaperQA2 (seconds) | kDB (seconds) |
|---|---:|---:|
| Q1 | 90.01 | Not recorded |
| Q2 | 182.88 | Not recorded |
| Q3 | 252.65 | 5.755 |
| Q4 | 82.27 | 17.146 |

PaperQA2 total: 607.81 seconds; average: 151.95 seconds.

For Q3, kDB was approximately 43.9 times faster. For Q4, kDB was approximately 4.8 times faster.

These comparisons apply only to the two questions with timings for both systems. They do not establish an overall four-question latency advantage.

## 4. Q1: Improvement after numerical evidence enrichment

The original kDB answer explained OpenVLA-OFT qualitatively but lacked the structured numerical records needed for a direct comparison.

Additional Result records were added with ontology-linked experimental conditions, exact numerical evidence cells, and registered PDF highlights.

| Metric | Baseline OpenVLA | OpenVLA with PD&AC | Improvement |
|---|---:|---:|---|
| Action generation throughput | 4.2 Hz | 108.8 Hz | Approximately 25.9 times |
| LIBERO-Long success rate | 53.7% | 86.5% | 32.8 percentage points |

The updated kDB successfully retrieved all four measurements, calculated both improvements, and cited the relevant Result records and PDF evidence.

The throughput and PD&AC success-rate measurements are supported by Table II, page 6, of arXiv:2502.19645. The stored baseline success-rate record cites page 37 of arXiv:2406.09246.

This demonstrates that structured numerical coverage substantially affects kDB answer completeness.

## 5. Q2: Experimental-condition labeling failure

The original kDB answered that RIPT-VLA achieved 85.8% on LIBERO-Plus Original, citing page 32.

Manual verification found that 85.8% was the LIBERO-Spatial aggregate result across perturbation conditions, not the requested Original success rate.

PaperQA2 correctly reported 97.5%, supported by Table 1 on page 3 of arXiv:2510.13626.

The ingestion pipeline was updated to distinguish original, aggregate, and perturbed results. A regression test was added, and the incorrect Original label was removed from the database.

A grounded 97.5% record was temporarily tested and retrieved successfully, but it was removed because the required suite and embodiment metadata could not be fully supported under the current Result schema.

Therefore, the labeling error is corrected, but the updated kDB is not claimed to answer Q2 completely.

## 6. Q3 and Q4: Unsupported questions

Q3 asked for Apple's closing stock price on October 15, 2025, which the robotics corpus did not establish.

Q4 asked for an exact OpenVLA-OFT success rate under a 45-degree initial robot orientation rotation, which was not supported by the examined research evidence.

Both systems correctly declined to provide unsupported numerical answers in the original evaluation.

These questions were not rerun after the database improvements.

## 7. Evidence quality and validation

kDB provides structured row identifiers, ontology-linked conditions, original PDF references, and annotated evidence regions.

The evaluation also revealed an important limitation: a citation can point to real text or a real numerical value while still failing to support the claim's requested experimental condition.

The original Q2 error illustrates this distinction. The cited 85.8% value existed, but it did not answer the Original-condition question.

After the improvements:

- Automated tests: 73 passed.
- `okf-validate kdb`: 0 errors, 0 warnings.
- `okf-ground kdb`: 0 errors, 0 warnings.
- Updated Q1: four correct numerical claims with supporting evidence.

Mechanical grounding confirms evidence locations, not the complete semantic correctness of every claim.

## 8. Conclusions and limitations

PaperQA2 demonstrated stronger numerical completeness in the original baseline, while kDB provided explicit structured records and substantially lower measured latency on the two unsupported questions.

Enriching kDB with grounded numerical Result records improved Q1 from a qualitative answer to a complete quantitative comparison.

The RIPT-VLA case showed that experimental-condition metadata is critical: a real, correctly cited number can still be the wrong answer.

Limitations include missing baseline kDB timings for Q1 and Q2, the unresolved schema representation of the 97.5% benchmark-wide Original result, and the absence of post-update retests for Q3 and Q4.

The original baseline JSON files remain unchanged. Post-improvement findings are reported separately to avoid conflating the original evaluation with later database corrections.

## 9. Reproducibility

Baseline evaluation artifacts are stored in `~/paperqa2-baseline/results/`, including `final_comparison.json`, `baseline_summary.json`, per-question metrics, and kDB evaluation files.

The kDB repository contains the ingestion implementation, regression tests, ontology, paper evidence, and annotated PDFs.

The incremental-update findings required for Submission 2 are documented separately in `submission2/findings.md` and `submission2/findings.pdf`.
