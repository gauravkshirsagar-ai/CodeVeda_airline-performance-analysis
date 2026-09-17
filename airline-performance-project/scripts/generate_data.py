"""
generate_data.py
-----------------
Generates realistic SYNTHETIC airline performance data for the
"Indian Airline On-Time Performance & Business Analysis" project.

Why synthetic?
DGCA publishes real OTP/cancellation data only as monthly PDFs, and
flight-level delay-reason data is not publicly available at all in
India. This script creates data that follows the SAME statistical
patterns as real DGCA reports (OTP ranges, seasonal dips, airline
differences) so you can build and demonstrate the full pipeline.
Swap this file's output for real data later without changing any
downstream script.

Output files (in data/raw/):
  1. airline_monthly_performance.csv   -> Section A (Airline Performance)
  2. flight_level.csv                  -> Section B (Flight-Level)
  3. airport_route.csv                 -> Section C (Airport / Route)
  4. passenger_value.csv               -> Section D (Passenger Value)
  5. weather_daily.csv                 -> Section E (External - Weather)
  6. passenger_complaints.csv          -> Section E (External - Complaints)
"""

import random
import csv
from datetime import date, timedelta

random.seed(42)

OUT_DIR = "/home/claude/airline-performance-project/data/raw"

AIRLINES = ["IndiGo", "Air India", "Akasa Air", "SpiceJet"]

# Base OTP tendencies per airline (roughly reflects real-world reputation
# patterns reported in DGCA summaries) -- used only to shape synthetic data
BASE_OTP = {"IndiGo": 0.82, "Air India": 0.71, "Akasa Air": 0.85, "SpiceJet": 0.68}
BASE_CANCEL = {"IndiGo": 0.015, "Air India": 0.03, "Akasa Air": 0.01, "SpiceJet": 0.045}

AIRPORTS = [
    ("DEL", "Delhi"), ("BOM", "Mumbai"), ("BLR", "Bengaluru"),
    ("MAA", "Chennai"), ("CCU", "Kolkata"), ("HYD", "Hyderabad"),
    ("PNQ", "Pune"), ("GOI", "Goa"), ("COK", "Kochi"), ("AMD", "Ahmedabad"),
]

DELAY_REASONS = [
    ("Weather", 0.20), ("ATC / Air Traffic", 0.18), ("Operational (Airline)", 0.30),
    ("Aircraft Rotation / Late Inbound", 0.20), ("Technical Snag", 0.07), ("Other", 0.05),
]

MONTHS = list(range(1, 13))
YEARS = [2023, 2024, 2025, 2026]  # 2026 will be truncated to YTD (Jan-Sep)


def month_seasonal_factor(month):
    """Monsoon (Jun-Sep) and winter fog (Dec-Jan) push delays up."""
    if month in (6, 7, 8, 9):
        return 1.25  # monsoon disruption
    if month in (12, 1):
        return 1.30  # winter fog, especially north India
    return 1.0


def weighted_choice(pairs):
    reasons, weights = zip(*pairs)
    return random.choices(reasons, weights=weights, k=1)[0]


def gen_airline_monthly():
    rows = []
    for year in YEARS:
        months = MONTHS if year != 2026 else list(range(1, 10))  # YTD through Sep 2026
        for month in months:
            for airline in AIRLINES:
                seasonal = month_seasonal_factor(month)
                flights_operated = random.randint(3800, 9500) if airline in ("IndiGo", "Air India") else random.randint(1200, 4200)

                base_otp = BASE_OTP[airline]
                otp = max(0.35, min(0.97, base_otp / seasonal + random.uniform(-0.04, 0.04)))
                cancel_rate = min(0.15, BASE_CANCEL[airline] * seasonal + random.uniform(-0.005, 0.01))
                cancel_rate = max(0.002, cancel_rate)

                cancelled = round(flights_operated * cancel_rate)
                remaining = flights_operated - cancelled
                on_time = round(remaining * otp)
                delayed = remaining - on_time

                rows.append({
                    "airline": airline,
                    "date": f"{year}-{month:02d}-01",
                    "year": year,
                    "month": month,
                    "flights_operated": flights_operated,
                    "on_time_flights": on_time,
                    "delayed_flights": delayed,
                    "cancelled_flights": cancelled,
                    "otp_pct": round(on_time / flights_operated * 100, 2),
                    "cancellation_pct": round(cancelled / flights_operated * 100, 2),
                })
    return rows


def gen_flight_level(airline_monthly, n_per_month=25):
    """Sample individual flights for a subset of months to keep file size reasonable."""
    rows = []
    flight_counter = {}
    for rec in airline_monthly:
        airline = rec["airline"]
        year, month = rec["year"], rec["month"]
        prefix = {"IndiGo": "6E", "Air India": "AI", "Akasa Air": "QP", "SpiceJet": "SG"}[airline]

        for _ in range(n_per_month):
            origin, origin_city = random.choice(AIRPORTS)
            dest, dest_city = random.choice([a for a in AIRPORTS if a[0] != origin])
            day = random.randint(1, 28)
            sched_dep_hr = random.randint(5, 22)
            sched_dep_min = random.choice([0, 10, 15, 20, 30, 40, 45, 50])

            flight_counter[airline] = flight_counter.get(airline, 1000) + 1
            flight_no = f"{prefix} {flight_counter[airline]}"

            seasonal = month_seasonal_factor(month)
            is_cancelled = random.random() < (BASE_CANCEL[airline] * seasonal)

            if is_cancelled:
                delay_minutes = None
                delay_reason = "Cancelled"
                actual_dep = ""
                actual_arr = ""
            else:
                is_delayed = random.random() > (BASE_OTP[airline] / seasonal)
                delay_minutes = 0
                if is_delayed:
                    delay_minutes = int(abs(random.gauss(45, 35))) + 15
                    delay_minutes = min(delay_minutes, 420)
                delay_reason = weighted_choice(DELAY_REASONS) if delay_minutes > 0 else "On Time"

                sched_dep = f"{year}-{month:02d}-{day:02d} {sched_dep_hr:02d}:{sched_dep_min:02d}"
                actual_dep_dt_min = sched_dep_min + delay_minutes
                actual_dep_hr = sched_dep_hr + actual_dep_dt_min // 60
                actual_dep_min = actual_dep_dt_min % 60
                actual_dep = f"{year}-{month:02d}-{day:02d} {actual_dep_hr % 24:02d}:{actual_dep_min:02d}"

                flight_duration_min = random.randint(60, 180)
                sched_arr_total = sched_dep_hr * 60 + sched_dep_min + flight_duration_min
                actual_arr_total = sched_arr_total + delay_minutes
                sched_arr = f"{sched_arr_total // 60 % 24:02d}:{sched_arr_total % 60:02d}"
                actual_arr = f"{actual_arr_total // 60 % 24:02d}:{actual_arr_total % 60:02d}"

            rows.append({
                "flight_number": flight_no,
                "airline": airline,
                "date": f"{year}-{month:02d}-{day:02d}",
                "origin": origin,
                "origin_city": origin_city,
                "destination": dest,
                "destination_city": dest_city,
                "scheduled_departure": f"{sched_dep_hr:02d}:{sched_dep_min:02d}",
                "actual_departure": actual_dep,
                "scheduled_arrival": sched_arr if not is_cancelled else "",
                "actual_arrival": actual_arr if not is_cancelled else "",
                "delay_minutes": delay_minutes if not is_cancelled else "",
                "delay_reason": delay_reason,
                "status": "Cancelled" if is_cancelled else ("Delayed" if delay_minutes else "On Time"),
            })
    return rows


def gen_airport_route(flight_rows):
    from collections import defaultdict
    agg = defaultdict(lambda: {"total": 0, "on_time": 0, "delayed": 0, "cancelled": 0})
    for f in flight_rows:
        key = (f["origin"], f["destination"])
        agg[key]["total"] += 1
        if f["status"] == "Cancelled":
            agg[key]["cancelled"] += 1
        elif f["status"] == "On Time":
            agg[key]["on_time"] += 1
        else:
            agg[key]["delayed"] += 1

    rows = []
    for (origin, dest), stats in agg.items():
        active = stats["total"] - stats["cancelled"]
        otp = round(stats["on_time"] / active * 100, 2) if active else 0
        rows.append({
            "origin": origin,
            "destination": dest,
            "route": f"{origin}-{dest}",
            "total_flights": stats["total"],
            "on_time_flights": stats["on_time"],
            "delayed_flights": stats["delayed"],
            "cancelled_flights": stats["cancelled"],
            "route_otp_pct": otp,
        })
    return rows


def gen_passenger_value(airline_monthly):
    """One synthetic fare/reliability record per airline per year (simplified)."""
    rows = []
    for year in YEARS:
        for airline in AIRLINES:
            recs = [r for r in airline_monthly if r["airline"] == airline and r["year"] == year]
            if not recs:
                continue
            avg_otp = sum(r["otp_pct"] for r in recs) / len(recs)
            avg_cancel = sum(r["cancellation_pct"] for r in recs) / len(recs)
            base_fare = {"IndiGo": 4800, "Air India": 6200, "Akasa Air": 4600, "SpiceJet": 4300}[airline]
            avg_fare = round(base_fare * random.uniform(0.9, 1.15))
            avg_travel_time_min = random.randint(90, 150)
            reliability_score = round((avg_otp * 0.6 + (100 - avg_cancel) * 0.4) / 10, 2)  # out of 10

            rows.append({
                "airline": airline,
                "year": year,
                "avg_fare_inr": avg_fare,
                "avg_travel_time_min": avg_travel_time_min,
                "avg_otp_pct": round(avg_otp, 2),
                "avg_cancellation_pct": round(avg_cancel, 2),
                "reliability_score_out_of_10": reliability_score,
            })
    return rows


def gen_weather_daily():
    rows = []
    for year in YEARS:
        months = MONTHS if year != 2026 else list(range(1, 10))
        for month in months:
            for airport, city in AIRPORTS:
                for day in [5, 15, 25]:  # sample 3 days/month per airport
                    seasonal = month_seasonal_factor(month)
                    disrupted = random.random() < (0.12 * seasonal)
                    condition = "Clear"
                    if disrupted:
                        condition = random.choice(["Heavy Rain", "Thunderstorm", "Fog", "Low Visibility"])
                    rows.append({
                        "date": f"{year}-{month:02d}-{day:02d}",
                        "airport": airport,
                        "city": city,
                        "weather_condition": condition,
                        "disruption_flag": 1 if disrupted else 0,
                    })
    return rows


def gen_complaints(airline_monthly):
    rows = []
    for r in airline_monthly:
        base_complaints = int(r["delayed_flights"] * random.uniform(0.02, 0.06)) + int(r["cancelled_flights"] * random.uniform(0.15, 0.30))
        rows.append({
            "airline": r["airline"],
            "year": r["year"],
            "month": r["month"],
            "complaints_count": base_complaints,
            "top_complaint_category": random.choice(
                ["Flight Delay", "Cancellation / Refund", "Baggage Handling", "Customer Service", "Rescheduling"]
            ),
        })
    return rows


def write_csv(rows, filename):
    if not rows:
        return
    path = f"{OUT_DIR}/{filename}"
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows):>6} rows -> {path}")


if __name__ == "__main__":
    airline_monthly = gen_airline_monthly()
    flight_level = gen_flight_level(airline_monthly)
    airport_route = gen_airport_route(flight_level)
    passenger_value = gen_passenger_value(airline_monthly)
    weather = gen_weather_daily()
    complaints = gen_complaints(airline_monthly)

    write_csv(airline_monthly, "airline_monthly_performance.csv")
    write_csv(flight_level, "flight_level.csv")
    write_csv(airport_route, "airport_route.csv")
    write_csv(passenger_value, "passenger_value.csv")
    write_csv(weather, "weather_daily.csv")
    write_csv(complaints, "passenger_complaints.csv")

    print("\nAll synthetic datasets generated successfully.")
