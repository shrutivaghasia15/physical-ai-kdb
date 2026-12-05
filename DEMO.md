# Physical AI kDB — Project Demo

## Before recording

- Open Terminal in the project repository.
- Set PATH if necessary:
  export PATH="/opt/homebrew/bin:/opt/homebrew/sbin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
- Use the restored lake for snapshot validation and the test lake for saving analyses.
- The final submitted database is snapshot 201, after corrections to the experimental-condition labeling.
- Never modify the original Submission 1 or Submission 2 exports.

## 1. Introduction (30 seconds)

Say:
"My project is a Physical AI knowledge database built from 31 robotics research papers. It extracts structured information about models, datasets, training relationships, and experimental results. Each claim is linked to evidence in the original paper."

Show:
  /usr/bin/find kdb/papers -maxdepth 1 -type f -name '*.pdf' | /usr/bin/wc -l
  /usr/bin/find kdb/annotated -maxdepth 1 -type f -name '*.pdf' | /usr/bin/wc -l

## 2. Validate the database (30 seconds)

Say:
"The database is checked for structural consistency and evidence grounding."

Run:
  uv run okf-validate kdb --lake-config "$HOME/my-kdb-recovery/restore-verification/kdb.toml"
  uv run okf-ground kdb --lake-config "$HOME/my-kdb-recovery/restore-verification/kdb.toml"

Expected: zero errors and zero warnings.

## 3. Ask a grounded question (60–90 seconds)

Say:
"The agent answers questions using structured database records rather than relying only on model-generated knowledge."

Run:
  PYDANTIC_AI_NO_BANNER=1 uv run kdb --config "$HOME/my-kdb-agent/kdb.toml" --kdb ./kdb ask --show "How does OpenVLA-OFT improve upon OpenVLA in terms of action prediction throughput and LIBERO-Long success rate?"

Show:
- OpenVLA: 4.2 Hz
- OpenVLA-OFT: 108.8 Hz
- Throughput improvement: approximately 25.9 times
- LIBERO-Long success: 53.7% versus 86.5%
- Supporting PDF evidence and bounding boxes

Note: These success-rate figures come from different paper evaluations and may not be directly comparable.

## 4. Save an Analysis (45–60 seconds)

Say:
"The agent can also save a grounded answer as a new Analysis record in DuckLake."

Use the separate test database.

Run:
  PYDANTIC_AI_NO_BANNER=1 uv run kdb --config "$HOME/my-kdb-save-test/kdb.toml" --kdb ./kdb ask --save "What success rate does OpenVLA achieve on LIBERO-Long?"

Expected:
- Answer: 53.7%
- Saved Analysis identifier

Note: This command creates a new test-lake snapshot and makes a paid model API request.

## 5. Question history (20–30 seconds)

Say:
"The system records previous questions, their answers, and the database snapshot and Git commit used to answer them. The saved Analysis was created in the separate test lake."

Run:
  uv run kdb --config "$HOME/my-kdb-save-test/kdb.toml" --kdb ./kdb history | /usr/bin/head -n 9

Show a recent entry with its snapshot and commit.

## 6. Incremental update (30–45 seconds)

Say:
"I held out the final paper and ingested it after the initial 30 papers. The database snapshots allow us to inspect exactly what changed."

Run:
  uv run okf-diff kdb --lake-config "$HOME/my-kdb-recovery/restore-verification/kdb.toml" --snapshots 187 201

Expected:
- 0 errors
- 17 informational row-change warnings (not validation errors)
- Added held-out paper and related record changes

## 7. Conclusion (20 seconds)

Say:
"The project demonstrates structured research extraction, evidence-grounded question answering, persistent analyses, and auditable incremental updates. I also compared its answers with PaperQA2 and documented the results."

Show:
- submission2/findings.pdf
- docs/evaluation.md

## Recording notes

- Target approximately 4–5 minutes, allowing extra time for API latency.
- Rehearse paid model calls before recording.
- Keep terminal text large and readable.
- Avoid displaying API keys.
- Do not run write commands against the historical submission exports.
