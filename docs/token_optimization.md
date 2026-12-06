# Physical AI kDB — Retrieval and Token Optimization Evaluation

## 1. Objective

This supplementary evaluation measures whether compact, targeted retrieval reduces LLM token consumption while preserving evidence-grounded answers.

It extends `docs/evaluation.md` without replacing the original PaperQA2 comparison or historical submission findings.

## 2. Experimental setup

- Model: Claude Sonnet 5.5 through OpenRouter.
- Database: Physical AI kDB, snapshot 210.
- Corpus: 31 robotics research papers.
- Comparison: original kDB retrieval versus optimized kDB retrieval.
- Evaluation: two research questions, one measured run per configuration.
- Token measurements: usage reported by the model API.

Both configurations used the same questions, model, and database snapshot. The optimized configuration changed retrieval behavior and agent instructions.

## 3. Optimization approach

The optimized agent introduced two compact retrieval tools:

1. `search_models`: searches model metadata and aliases without returning full evidence.
2. `search_results`: searches numerical Result metadata using model, benchmark, suite, and metric filters, with optional exact model-IRI matching.

The agent instructions prioritize compact discovery followed by targeted evidence retrieval. Exact model filtering helps distinguish OpenVLA from OpenVLA-OFT. Separate citations are requested for individual numerical results.

Existing retrieval tools and the citation validator were retained.

## 4. Token consumption

| Question | Original input | Original output | Original total | Optimized input | Optimized output | Optimized total | Reduction |
|---|---:|---:|---:|---:|---:|---:|---:|
| OpenVLA LIBERO-Long success rate | 18,701 | 554 | 19,255 | 9,967 | 372 | 10,339 | 46.30% |
| OpenVLA-OFT comparison | 354,284 | 4,108 | 358,392 | 80,926 | 1,798 | 82,724 | 76.92% |
| **Combined** | **372,985** | **4,662** | **377,647** | **90,893** | **2,170** | **93,063** | **75.36%** |

Model requests:

- OpenVLA success-rate question: 6 original, 3 optimized.
- OpenVLA-OFT comparison: 7 original, 8 optimized.

The optimized Q2 run used more requests but substantially fewer tokens, consistent with reduced retrieval-context volume.

## 5. Answer quality and evidence

### OpenVLA LIBERO-Long success rate

The optimized answer reported 53.7% with reported uncertainty of ±1.3%, citing the OpenVLA Result record.

The evidence entry points to page 37 of arXiv:2406.09246 and contains the quote `53.7±1.3%`. The Result record reports 1,500 trials, although that count is not independently established by the displayed evidence quote.

### OpenVLA-OFT comparison

Four numerical results were retrieved with individual evidence entries:

| Metric | OpenVLA | OpenVLA-OFT (PD&AC) |
|---|---:|---:|
| Action generation throughput | 4.2 Hz | 108.8 Hz |
| LIBERO-Long success rate | 53.7% | 86.5% |

The throughput ratio is approximately 25.9 times. The difference between the reported success rates is 32.8 percentage points.

The throughput results and OpenVLA-OFT success rate are linked to page 6 of arXiv:2502.19645. The 53.7% OpenVLA success rate is linked to page 37 of arXiv:2406.09246.

Because the success-rate figures come from different source papers, the difference is descriptive and must not be interpreted as a controlled, matched-condition improvement.

The available structured evidence did not establish a quantitative fine-tuning-cost comparison. No unsupported numerical fine-tuning-efficiency claim is made.

## 6. Validation

The optimization branch passed 79 automated tests.

Validation of the evaluation bundle produced:

- `okf-validate`: 0 errors, 0 warnings.
- `okf-ground`: 0 errors, 0 warnings.

These checks establish structural validity and mechanical evidence grounding. They do not independently prove the semantic correctness or comparability of every cited result.

## 7. Limitations

- Only two questions were benchmarked.
- Each configuration was measured once; no variance or confidence intervals were estimated.
- Model nondeterminism may influence token consumption and answer content.
- The experiment used one model and one database snapshot.
- Q2 success-rate figures are drawn from different papers.
- A quantitative fine-tuning-cost comparison remains unsupported.
- Results do not establish equivalent accuracy across a broader question set.
- The optimization experiment is separate from historical Submission 1 and Submission 2 snapshots.

## 8. Reproducibility

Optimization branch: `q2-token-optimization`.

Optimization commit before this supplementary report: `7b3ab11`.

Evaluation workspace: `~/kdb-token-evaluation`.

Saved measurement artifacts:

- `kdb_q1_token_results.json`
- `kdb_q1_optimized_results.json`
- `kdb_q2_token_results.json`
- `kdb_q2_citations_results.json`

Benchmark scripts and the evaluation database are maintained in the evaluation workspace.

## 9. Conclusion

For these two measured questions, optimized kDB retrieval reduced total token consumption from 377,647 to 93,063 tokens, a reduction of 75.36%.

The optimized answers preserved the verified numerical results and their evidence references. The findings support compact metadata discovery and targeted evidence retrieval as useful techniques for reducing context consumption in this evaluation, while broader accuracy and performance claims require additional repeated experiments.
