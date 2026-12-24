# Offline runner

Python 3.10+ standard library only.

1. python benchmark/runner.py prepare /path/to/new-run
2. Execute jobs.json in independent model sessions; use skill as additional instructions only when nonempty. Keep model settings identical. Save JSON array of {"id":"...","answer":"..."}.
3. python benchmark/runner.py blind /path/to/new-run --input responses.json
4. Give only blind.json and evaluator/rubric.md to reviewers. Save JSON array of {"id":"...","scores":[2,1,2,2,null,2]} in rubric order.
5. python benchmark/runner.py report /path/to/new-run --input scores.json

Ratings are integers 0/1/2 or null for N/A. Paired masks must match; all-null ratings are rejected. Scores are normalized to 100. Old fractional score files require migration.

Keep private-key.json and jobs.json away from reviewers. Keep run outputs outside the repository. This runner computes paired means and wins/ties/losses only; reviewer agreement, safety flags and uncertainty analysis remain manual. No network calls or model execution. Dataset hash is checked before blinding. Outputs are never overwritten.
