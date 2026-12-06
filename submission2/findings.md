# Submission 2 — Incremental Update Findings

**Student:** Shruti Vaghasia  
**NetID:** sv3454  
**Team:** shruti-sv3454  
**Held-out paper:** *LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models* (arXiv:2510.13626, v3)  
**Comparison:** Submission 1 snapshot 187 → Submission 2 snapshot 201

## 1. Incremental changes and supporting evidence

The held-out paper ingestion produced **17 net changes: 9 additions (including four media records) and 8 modifications**. The following page references are from the held-out LIBERO-Plus paper unless otherwise stated.

| Table | Record and change | Evidence / explanation |
|---|---|---|
| papers | **Added:** LIBERO-Plus (2510.13626) | Registered held-out paper, version 3 |
| models | **Added:** RIPT-VLA | p. 18; reinforcement-learning post-training |
| models | **Added:** WorldVLA | p. 17; autoregressive action-world modeling |
| models | **Modified:** π0-FAST | p. 16; refined FAST tokenization description |
| models | **Modified:** NORA | p. 16; added architectural information |
| models | **Modified:** OpenVLA | pp. 2, 15; additional model and evaluation context |
| models | **Modified:** OpenVLA-OFT | pp. 5–7, 20–21; instruction-sensitivity findings |
| models | **Modified:** UniVLA | p. 17; discrete latent-action modeling |
| models | **Modified:** VLA Models | p. 1; sensitivity to camera and initial-state perturbations |
| datasets | **Modified:** Open X-Embodiment | pp. 16–17; expanded supporting evidence |
| trained_on | **Added:** NORA → Open X-Embodiment | p. 17; pretraining relationship |
| trained_on | **Modified:** OpenVLA → Open X-Embodiment | p. 16; role corrected from fine-tuning to pretraining |
| results | **Added:** RIPT-VLA, 85.8% Total across perturbation categories (Aggregate) | p. 32, Table 10; RIPT-VLA, Spatial, Total column |
| kdb.media | **Added:** four registered media records | Original paper and annotated evidence copies |

The modified model and dataset records retain prior evidence while incorporating more specific information from LIBERO-Plus. The update is incremental rather than a replacement of the earlier knowledge base.

## 2. Findings, revisions, and contradictions

**Robustness:** LIBERO-Plus reports sensitivity of VLA performance to perturbations, including camera viewpoint and robot initial-state changes (p. 1). This qualifies interpretations of results measured under original conditions: an original-setting success rate is not, by itself, evidence of robustness under perturbations.

**Training-role revision:** The OpenVLA → Open X-Embodiment relationship changed from `fine-tuning` to `pretraining` in the database. The original OpenVLA paper (2406.09246, p. 2) describes fine-tuning a pretrained vision-language backbone on Open X-Embodiment trajectories, whereas LIBERO-Plus (2510.13626, p. 16) describes OpenVLA as pretrained on Open X-Embodiment before supervised fine-tuning. These descriptions reflect different training-stage terminology, not a proven contradiction. The database revision follows the held-out paper's classification.

**Additional grounded knowledge:** RIPT-VLA's reinforcement-learning post-training (p. 18), WorldVLA's action-world modeling (p. 17), and NORA's Open X-Embodiment pretraining (p. 17) extend the original knowledge base.

No definitive claim-level contradiction supported by two separately identified conflicting sources was established. Consequently, no `contested` rows were created; the table contains zero rows at both snapshots.

## 3. Evidence corrections and reproducibility

Three incomplete LIBERO-Plus Results—OpenVLA 1.1%, OpenVLA-OFT 59.7%, and OpenVLA-OFT 97.1%—were removed through a logged `DeleteObjects` action. Their required experimental conditions were incomplete, and the evidence referenced broad table rows rather than individual numerical cells.

The RIPT-VLA 85.8% result was initially mislabeled as Original in snapshot 199. Table 10 (p. 32) identifies 85.8% as the Total across perturbation categories for RIPT-VLA on LIBERO-Spatial. Two logged actions corrected this in snapshots 200–201: the Aggregate result was inserted and the incorrectly labeled Original result was deleted. Snapshot 201 contains only the corrected Aggregate result. The Original-condition value of 97.5% (Table 1, p. 3) was not added because its required experimental conditions could not be fully established.

**Validation:** `okf-validate`: 0 errors, 0 warnings; `okf-ground`: 0 errors, 0 warnings; `okf-diff` (187 → 201): 0 errors, 17 informational warnings.

**Baseline verification:** Snapshot 187 was independently restored from the Submission 1 export. It contains 30 paper records and no held-out paper record. Snapshot 201 was independently restored from the final Submission 2 export and contains 31 paper records, including LIBERO-Plus. Both lake exports were successfully restored with manifest/hash verification.
