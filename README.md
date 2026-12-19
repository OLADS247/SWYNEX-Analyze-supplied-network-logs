# SWYNEX Task 02 — Analyze Supplied Network Logs

## Project overview
This project analyzes the fictional SWYNEX practice network-event dataset. It groups events by asset, summarizes recorded decisions, and highlights records that merit manual review.

## Files
- `practice-data.csv` — original supplied practice input.
- `data-dictionary.csv` — field descriptions and documented value constraints.
- `log-analysis.csv` — all 24 events grouped by asset with analyst notes.
- `asset-summary.csv` — event and decision counts by asset.
- `validation-template.csv` — three documented validation cases and outcomes.
- `validation-evidence.md` — expected and observed validation evidence.
- `build_analysis.py` — reproducible analysis script (Python 3 standard library).
- `workflow.md` — input-to-output workflow and limitations.

## Findings
The dataset contains 24 records across three fictional assets:
- LAB-01: 8 events
- LAB-02: 10 events
- LAB-03: 6 events

Recorded decisions: 7 allow, 5 deny, and 12 review.

Four records are marked as manual-review candidates using transparent screening rules:
1. `access_denied` with decision `allow`.
2. `high` severity with decision `allow`.

These are screening candidates only, **not confirmed false positives**. The supplied fields contain no ground-truth labels or supporting event context to establish that an alert is false.

## Tools and method
The supplied CSV and data dictionary were reviewed. The analysis preserves the six source fields and adds analyst assessment and notes. The included Python script uses only the Python 3 standard library to validate the input and regenerate the analysis and asset summary.

## Validation
Three cases are documented: normal input, missing input, and an invalid severity value. See `validation-evidence.md` and `validation-template.csv`.

## Assumptions and limitations
- All data is fictional practice data supplied for this exercise.
- The analysis does not infer attacker intent or confirm false positives.
- The manual-review rules are simple screening heuristics, not a production detection rule.
- The script has not been executed on the submission computer; Python 3 is required to run it.
- No real systems were accessed and no live network activity was performed.

## Reproduction
Place `practice-data.csv` and `build_analysis.py` in the same directory, install Python 3, then run:

```bash
python build_analysis.py
```

The script writes `log-analysis.csv` and `asset-summary.csv` in the same directory.
