#!/usr/bin/env python3
"""Summarize service events from a CSV log file.

Reads data/events.csv, ignores incomplete or invalid rows, and writes a
per-service summary (total events, error events, average duration).
"""

import csv
import math
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "events.csv"
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "daily_summary.csv"

REQUIRED_COLUMNS = ["event_time", "service", "level", "duration_ms", "status_code"]
SUMMARY_COLUMNS = ["service", "total_events", "error_events", "avg_duration_ms"]


def validate_row(row):
    """Return a clean event dict, or None if the row is incomplete or invalid."""
    values = {}
    for column in REQUIRED_COLUMNS:
        value = (row.get(column) or "").strip()
        if value == "":
            return None  # incomplete record
        values[column] = value

    try:
        duration = float(values["duration_ms"])
    except ValueError:
        return None  # not a number
    if not math.isfinite(duration) or duration < 0:
        return None  # nan, inf or negative

    return {
        "service": values["service"],
        "level": values["level"].upper(),
        "duration_ms": duration,
    }


def iter_events(input_path, stats=None):
    """Yield valid events one at a time (streaming; the file is never fully loaded).

    stats: optional dict; "valid" and "skipped" counters are updated if given.
    Raises FileNotFoundError / ValueError for a missing file or missing columns.
    """
    path = Path(input_path)
    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")

    with path.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None:
            return  # completely empty file: no events
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required column(s): {', '.join(missing)}")

        for row in reader:
            event = validate_row(row)
            if event is None:
                if stats is not None:
                    stats["skipped"] = stats.get("skipped", 0) + 1
            else:
                if stats is not None:
                    stats["valid"] = stats.get("valid", 0) + 1
                yield event


def summarize(events):
    """Aggregate events per service and return a list of summary dicts."""
    totals = {}
    for event in events:
        service = event["service"]
        if service not in totals:
            totals[service] = {"total": 0, "errors": 0, "duration_sum": 0.0}
        totals[service]["total"] += 1
        totals[service]["duration_sum"] += event["duration_ms"]
        if event["level"] == "ERROR":
            totals[service]["errors"] += 1

    summary = []
    for service in sorted(totals):
        t = totals[service]
        summary.append(
            {
                "service": service,
                "total_events": t["total"],
                "error_events": t["errors"],
                "avg_duration_ms": round(t["duration_sum"] / t["total"], 2),
            }
        )
    return summary


def write_summary(summary, output_path):
    """Write the summary rows to a CSV file, creating parent folders if needed."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=SUMMARY_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary)


def main():
    stats = {"valid": 0, "skipped": 0}
    try:
        summary = summarize(iter_events(DEFAULT_INPUT, stats))
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if stats["valid"] + stats["skipped"] == 0:
        print(f"Error: input file is empty or has no data rows: {DEFAULT_INPUT}",
              file=sys.stderr)
        return 1
    if stats["valid"] == 0:
        print("Error: no valid events found (all rows are incomplete or invalid).",
              file=sys.stderr)
        return 1

    write_summary(summary, DEFAULT_OUTPUT)
    print(f"Processed {stats['valid']} valid row(s), skipped {stats['skipped']} invalid row(s).")
    print(f"Summary written to {DEFAULT_OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())# Usage: python3 src/process_logs.py
