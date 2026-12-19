#!/usr/bin/env python3
"""Build grouped network-log analysis from the supplied fictional practice CSV."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

INPUT = Path("practice-data.csv")
ANALYSIS_OUTPUT = Path("log-analysis.csv")
SUMMARY_OUTPUT = Path("asset-summary.csv")
REQUIRED = ["event_id", "asset", "service", "severity", "event_type", "decision"]
VALID_SEVERITIES = {"low", "medium", "high"}
VALID_DECISIONS = {"allow", "deny", "review"}

def main():
    if not INPUT.is_file():
        raise FileNotFoundError(f"Input file not found: {INPUT}")

    with INPUT.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or any(name not in reader.fieldnames for name in REQUIRED):
            raise ValueError(f"Input must contain columns: {', '.join(REQUIRED)}")
        records = list(reader)

    if not records:
        raise ValueError("Input contains no data records.")

    seen = set()
    for line_number, row in enumerate(records, start=2):
        for field in REQUIRED:
            if row.get(field) is None or not row[field].strip():
                raise ValueError(f"Missing {field} at CSV line {line_number}.")
        event_id = row["event_id"].strip()
        if event_id in seen:
            raise ValueError(f"Duplicate event_id: {event_id}")
        seen.add(event_id)
        if row["severity"].strip() not in VALID_SEVERITIES:
            raise ValueError(f"Invalid severity at line {line_number}: {row['severity']}")
        if row["decision"].strip() not in VALID_DECISIONS:
            raise ValueError(f"Invalid decision at line {line_number}: {row['decision']}")

    grouped = defaultdict(list)
    for row in records:
        grouped[row["asset"]].append(row)

    analysis_fields = REQUIRED + ["analyst_assessment", "analyst_note"]
    summary_fields = ["asset", "total_alerts", "allow_count", "deny_count",
                      "review_count", "manual_review_candidates"]
    summary_rows = []
    totals = Counter()

    with ANALYSIS_OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=analysis_fields)
        writer.writeheader()
        for asset in sorted(grouped):
            rows = sorted(grouped[asset], key=lambda item: item["event_id"])
            counts = Counter(row["decision"] for row in rows)
            candidates = 0
            for row in rows:
                flagged = ((row["event_type"] == "access_denied" and row["decision"] == "allow")
                           or (row["severity"] == "high" and row["decision"] == "allow"))
                if flagged:
                    candidates += 1
                    reason = ("Access-denied event recorded as allow."
                              if row["event_type"] == "access_denied"
                              else "High-severity event recorded as allow.")
                    assessment = "Manual-review candidate"
                    note = reason + " Verify context before classification."
                elif row["decision"] == "review":
                    assessment = "No false-positive conclusion from supplied fields"
                    note = "Review decision; supplied fields do not establish false-positive status."
                else:
                    assessment = "No false-positive conclusion from supplied fields"
                    note = "No screening flag; retain recorded event for context."
                writer.writerow({**{field: row[field] for field in REQUIRED},
                                 "analyst_assessment": assessment, "analyst_note": note})
            summary_rows.append({"asset": asset, "total_alerts": len(rows),
                                 "allow_count": counts["allow"], "deny_count": counts["deny"],
                                 "review_count": counts["review"],
                                 "manual_review_candidates": candidates})
            totals.update(counts)

    with SUMMARY_OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=summary_fields)
        writer.writeheader()
        writer.writerows(summary_rows)
        writer.writerow({"asset": "TOTAL", "total_alerts": len(records),
                         "allow_count": totals["allow"], "deny_count": totals["deny"],
                         "review_count": totals["review"],
                         "manual_review_candidates": sum(r["manual_review_candidates"] for r in summary_rows)})

    print(f"Processed {len(records)} records across {len(grouped)} assets.")
    print(f"Wrote {ANALYSIS_OUTPUT} and {SUMMARY_OUTPUT}.")

if __name__ == "__main__":
    main()
