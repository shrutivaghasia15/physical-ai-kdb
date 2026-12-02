# Submission 2 — Incremental Update Findings

**Team:** shruti-sv3454  
**Held-out paper:** LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models (arXiv:2510.13626, v3)  
**DuckLake comparison:** pre-ingestion snapshot 187 → recovered snapshot 199

## 1. Changes after ingesting the held-out paper

The incremental update added 9 records and modified 8 existing records. The comparison passed `okf-diff` with zero errors.

| Table | Added or changed records | Supporting evidence / reason |
|---|---|---|
| papers | Added LIBERO-Plus (2510.13626) | Registered held-out paper |
| models | Added RIPT-VLA | p. 18: reinforcement-learning post-training |
| models | Added WorldVLA | p. 17: autoregressive action-world modeling |
| models | Updated π0-FAST | Revised model description and FAST tokenization evidence |
| models | Updated NORA | Added architectural detail about Qwen-2.5-VL-3B |
| models | Updated OpenVLA | Revised description using additional VLA analysis |
| models | Updated OpenVLA-OFT | Added findings about instruction sensitivity |
| models | Updated UniVLA | Revised description of discrete latent-action modeling |
| models | Updated VLA Models | p. 1: camera-viewpoint and initial-state sensitivity |
| datasets | Updated Open X-Embodiment | Expanded supporting evidence |
| trained_on | Added NORA → Open X-Embodiment | p. 17: pretraining relationship |
| trained_on | Updated OpenVLA → Open X-Embodiment | Reclassified training role from fine-tuning to pretraining |
| results | Added RIPT-VLA, LIBERO-Spatial, 85.8% | p. 32: individually highlighted numerical value |
| kdb.media | Added four media records | Original paper and annotated evidence copies |

The model and dataset updates preserve previously recorded evidence while incorporating additional grounded information. The modified records are not necessarily contradictions; several are expanded or more specific descriptions.

## 2. Findings and superseded claims

LIBERO-Plus reports that VLA performance can degrade substantially under perturbations, including camera viewpoint and robot initial-state changes (p. 1). This qualifies broad performance interpretations from earlier evaluations: success rates under original conditions should not automatically be interpreted as robustness under changed conditions.

The OpenVLA → Open X-Embodiment training relationship was revised from a fine-tuning classification to pretraining. This is a change in the recorded relationship, not evidence that the model was never fine-tuned.

The update also records RIPT-VLA's reinforcement-learning post-training approach (p. 18), WorldVLA's combined action-world modeling (p. 17), and NORA's Open X-Embodiment pretraining relationship (p. 17).

No definitive claim-level contradiction with a separately identified earlier source was established in this comparison. Therefore, no `contested` rows were created. The `contested` table contains zero rows at both snapshots 187 and 199.

## 3. Evidence corrections and validation

Three incomplete LIBERO-Plus numerical Results (OpenVLA 1.1%, OpenVLA-OFT 59.7%, and OpenVLA-OFT 97.1%) were removed using the logged `DeleteObjects` action because required conditions were missing and their evidence referenced entire table rows.

The retained RIPT-VLA 85.8% Result was corrected through logged `UpsertObjects` actions. Its evidence points to the exact value on page 32, with bounding box `[467.54, 504.71, 484.97, 514.67]`. The matching annotated PDF was registered through `RegisterMedia`.

**Final checks:** `okf-validate`: 0 errors, 0 warnings; `okf-ground`: 0 errors, 0 warnings; `okf-diff` (187 → 199): 0 errors, 17 informational warnings.

Snapshot 187 is verified as a pre-ingestion baseline: it contains no held-out paper record or rows citing that PDF. Its identity as the exact Submission 1 export snapshot has not been independently established.
