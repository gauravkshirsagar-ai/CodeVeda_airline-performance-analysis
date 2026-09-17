"""
clean_data.py
-------------
STEP 5 of the BA lifecycle: Data Cleaning & Transformation.

Reads raw CSVs from data/raw/, applies cleaning rules, and writes
cleaned versions to data/processed/. This is also where a real
DGCA-extracted dataset would plug in later -- just point RAW_DIR
to the new files and re-run.

Cleaning steps demonstrated (mention these explicitly in your report):
  1. Standardising airline names (strip whitespace, consistent casing)
  2. Parsing dates into proper datetime / year / month columns
  3. Handling missing values (e.g. blank delay_minutes for cancelled flights)
  4. Removing duplicate flight records
  5. Deriving new columns needed for analysis (delay_bucket, is_weekend, etc.)
"""

import csv
from datetime import datetime

RAW_DIR = "/home/claude/airline-performance-project/data/raw"
PROC_DIR = "/home/claude/airline-performance-project/data/processed"


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(rows, path):
    if not rows:
        print(f"WARNING: no rows to write for {path}")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Cleaned {len(rows):>6} rows -> {path}")


def clean_airline_monthly():
    rows = read_csv(f"{RAW_DIR}/airline_monthly_performance.csv")
    seen = set()
    cleaned = []
    for r in rows:
        r["airline"] = r["airline"].strip().title()
        key = (r["airline"], r["date"])
        if key in seen:          # drop duplicates
            continue
        seen.add(key)
        r["year"] = int(r["year"])
        r["month"] = int(r["month"])
        r["flights_operated"] = int(r["flights_operated"])
        r["on_time_flights"] = int(r["on_time_flights"])
        r["delayed_flights"] = int(r["delayed_flights"])
        r["cancelled_flights"] = int(r["cancelled_flights"])
        r["otp_pct"] = float(r["otp_pct"])
        r["cancellation_pct"] = float(r["cancellation_pct"])
        cleaned.append(r)
    return cleaned


def delay_bucket(minutes):
    if minutes == "" or minutes is None:
        return "N/A (Cancelled)"
    m = int(minutes)
    if m == 0:
        return "On Time"
    if m <= 15:
        return "0-15 min"
    if m <= 60:
        return "16-60 min"
    if m <= 180:
        return "1-3 hrs"
    return "3+ hrs"


def clean_flight_level():
    rows = read_csv(f"{RAW_DIR}/flight_level.csv")
    seen = set()
    cleaned = []
    for r in rows:
        r["airline"] = r["airline"].strip().title()
        r["flight_number"] = r["flight_number"].strip().upper()

        key = (r["flight_number"], r["date"], r["scheduled_departure"])
        if key in seen:           # drop exact duplicate flight records
            continue
        seen.add(key)

        # Handle missing delay_minutes (cancelled flights) explicitly
        # instead of leaving a blank cell -> avoids silent errors downstream
        r["delay_minutes"] = r["delay_minutes"] if r["delay_minutes"] != "" else None
        r["delay_bucket"] = delay_bucket(r["delay_minutes"])

        # Derive day-of-week / weekend flag (useful for pattern analysis)
        try:
            dt = datetime.strptime(r["date"], "%Y-%m-%d")
            r["day_of_week"] = dt.strftime("%A")
            r["is_weekend"] = 1 if dt.weekday() >= 5 else 0
        except ValueError:
            r["day_of_week"] = ""
            r["is_weekend"] = ""

        cleaned.append(r)
    return cleaned


def clean_passthrough(filename):
    """For files needing only airline-name standardisation."""
    rows = read_csv(f"{RAW_DIR}/{filename}")
    for r in rows:
        if "airline" in r:
            r["airline"] = r["airline"].strip().title()
    return rows


if __name__ == "__main__":
    write_csv(clean_airline_monthly(), f"{PROC_DIR}/airline_monthly_performance_clean.csv")
    write_csv(clean_flight_level(), f"{PROC_DIR}/flight_level_clean.csv")
    write_csv(clean_passthrough("airport_route.csv"), f"{PROC_DIR}/airport_route_clean.csv")
    write_csv(clean_passthrough("passenger_value.csv"), f"{PROC_DIR}/passenger_value_clean.csv")
    write_csv(clean_passthrough("weather_daily.csv"), f"{PROC_DIR}/weather_daily_clean.csv")
    write_csv(clean_passthrough("passenger_complaints.csv"), f"{PROC_DIR}/passenger_complaints_clean.csv")

    print("\nData cleaning complete. Cleaned files are in data/processed/")
