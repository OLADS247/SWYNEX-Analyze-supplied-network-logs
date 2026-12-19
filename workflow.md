# Workflow — Original Input to Analysis Output

## Inputs
1. `practice-data.csv` — original fictional event records.
2. `data-dictionary.csv` — field meanings and documented constraints.

## Processing
1. Read the supplied CSV without changing the original input.
2. Confirm the required six columns are present.
3. Check that event IDs are unique and required fields are populated.
4. Group records by asset.
5. Count total records and each recorded decision per asset.
6. Flag manual-review candidates where either:
   - event_type is `access_denied` and decision is `allow`; or
   - severity is `high` and decision is `allow`.
7. Add an analyst note explaining why a candidate needs review.
8. Export the grouped analysis and asset summary.

## Outputs
- `log-analysis.csv`
- `asset-summary.csv`

## Validation
See `validation-template.csv` and `validation-evidence.md` for normal-input, missing-input and invalid-severity cases.

## Interpretation
A manual-review candidate is not automatically a false positive. Confirmation requires contextual evidence that is not present in the supplied six fields.

## Reproducibility note
`build_analysis.py` is included as a reproducibility aid and uses Python 3 standard-library modules. It has not been executed on the submission computer; Python 3 must be installed before running it.
