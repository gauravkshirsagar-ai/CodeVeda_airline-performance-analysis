# Business Requirements Document (BRD)
## Project: Indian Airline On-Time Performance & Business Analysis

**Prepared by:** Gaurav Kshirsagar
**Role:** Business Analyst / Data Analyst
**Date:** [Fill in submission date]

---

## 1. Business Problem

Indian airlines face persistent challenges with flight delays and
cancellations, which affect passenger satisfaction, airline reputation,
and operational costs. Airline management, regulators (DGCA), and
passengers all need clear visibility into **which airlines, routes, and
time periods** are most affected, and **why**, in order to make informed
decisions.

## 2. Business Objective

To analyze historical flight performance data (2023–2026 YTD) across
major Indian carriers and deliver a data-driven report and dashboard
that:
- Measures On-Time Performance (OTP) and cancellation trends
- Identifies root causes of delays
- Benchmarks airlines against each other
- Recommends concrete actions to improve reliability

## 3. Key Business Questions

1. What is the overall OTP and cancellation rate, and how has it trended
   year over year?
2. Which airline performs best/worst, and on which routes/airports?
3. What are the leading causes of delay (weather, ATC, operational,
   technical)?
4. Is there a relationship between fare, travel time, and reliability?
5. What actions would most improve performance, and what is the
   expected impact?

## 4. Stakeholders

| Stakeholder | Interest |
|---|---|
| Airline Operations Management | Reduce delays, improve OTP, cut costs |
| Regulatory body (DGCA) | Monitor compliance and consumer protection |
| Passengers | Choose reliable airlines/routes |
| Business Analyst (this project) | Translate data into decisions |

## 5. Scope

**In scope:**
- 4 airlines: IndiGo, Air India, Akasa Air, SpiceJet
- Time period: 2023–2026 (YTD)
- OTP, cancellation, delay-reason, route/airport, and fare analysis
- Power BI dashboard + SQL/Python analysis + recommendations report

**Out of scope:**
- International routes
- Real-time flight tracking
- Individual passenger-level complaint resolution

## 6. Key Performance Indicators (KPIs)

| KPI | Definition |
|---|---|
| OTP % | On-time flights ÷ flights operated × 100 |
| Cancellation % | Cancelled flights ÷ flights operated × 100 |
| Avg. Delay (minutes) | Average delay across delayed flights |
| Route OTP % | OTP % calculated per specific route |
| Reliability Score (0-10) | Weighted score combining OTP + cancellation consistency |
| Overall Performance Score | Weighted scorecard: OTP (40%) + Cancellation (30%) + Reliability (30%) |

## 7. Data Sources

| Source | Data Provided | Notes |
|---|---|---|
| DGCA Monthly Reports (real-world) | Airline-wise OTP %, cancellation % | Published as PDF; would need extraction for production use |
| Synthetic dataset (this project) | Flight-level, airport/route, weather, complaints | Statistically modeled on real DGCA patterns — used to demonstrate the full pipeline where public flight-level data isn't available |

> **Note on data:** India does not publish flight-level delay-reason data
> publicly (unlike the US DOT/BTS). For this academic project, a
> synthetic dataset was generated that mirrors realistic OTP ranges,
> seasonal patterns (monsoon/winter dips), and airline-specific
> tendencies reported in DGCA summaries. This is disclosed transparently
> in the methodology so the analysis approach — not the specific
> numbers — is the deliverable being evaluated.

## 8. Deliverables

1. This BRD
2. Data cleaning & transformation scripts (Python)
3. SQL analysis queries
4. Power BI dashboard (Executive, Comparison, Root Cause, Route views)
5. Root cause analysis & recommendations report
6. GitHub repository as portfolio proof

## 9. Assumptions & Constraints

- Delay-reason categorization is modeled using realistic distributions,
  not sourced from a real disclosed dataset (disclosed above).
- Fare data is approximate/representative, not live pricing.
- Analysis is at monthly granularity for trends; flight-level sample is
  used for root-cause and route patterns.

## 10. Success Criteria

The project is successful if it clearly answers the 5 business
questions in Section 3, with a working dashboard and at least 5
actionable, data-backed recommendations.
## Recommendations

1. Weather and Technical Snag are the top two delay causes (~50% combined) — airlines should build in extra buffer time and improve maintenance scheduling.
2. Akasa Air has the best OTP (75.77%), Spicejet the worst (57.63%) — Spicejet should focus on operational efficiency.
3. [तुमच्या Route & Airport chart मधला worst route/airport टाका] needs additional buffer time and resource planning.
4. OTP drops during monsoon months — airlines should plan extra staffing/contingency during this period.