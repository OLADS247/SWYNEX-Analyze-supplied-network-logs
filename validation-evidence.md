# SWYNEX Task 02 — Validation Evidence

## Project
Analyze Supplied Network Logs

## Test environment
- Input: `practice-data.csv`
- Tool used for validation: Python with pandas in a local preparation environment
- Dataset: fictional SWYNEX practice data

## T01 — Normal input
**Expected:** Load 24 records, verify unique event IDs, group by asset, and summarize decisions.

**Observed:**
- 24 records loaded.
- 24 unique event IDs.
- LAB-01: 8 records; LAB-02: 10; LAB-03: 6.
- Allow: 7; deny: 5; review: 12.
- Four manual-review candidates identified.

**Evidence:** Record-count, uniqueness, decision-count and asset-grouping checks.

**Result:** PASS

## T02 — Missing input
**Expected:** Detect a missing input file and stop rather than continue with an empty or assumed dataset.

**Observed:** A test using a non-existent CSV path raised `FileNotFoundError`. No analysis was produced.

**Evidence:** File-loading operation returned `FileNotFoundError`.

**Result:** PASS

## T03 — Constraint violation
**Expected:** Detect a severity value outside the documented values.

**Observed:** A temporary copy was changed so EVENT-0001 had severity `urgent`. The invalid value was detected. The original `practice-data.csv` was not changed.

**Evidence:** `EVENT-0001 | urgent`

**Result:** PASS

## Limitation
These tests validate loading, grouping and the documented severity constraint. They do not prove that any event is a confirmed false positive. The supplied dataset contains no ground-truth evidence for that conclusion.

## Conclusion
All three documented validation cases passed their checks in the preparation environment. The included script has not been run on the user's submission computer.
