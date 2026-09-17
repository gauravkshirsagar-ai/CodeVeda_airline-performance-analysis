# Indian Airline On-Time Performance & Business Analysis

A full Business Analyst project: from requirements gathering to a
Power BI dashboard, covering IndiGo, Air India, Akasa Air, and SpiceJet
(2023–2026 YTD).

## Project Structure

```
airline-performance-project/
├── README.md                  <- you are here
├── docs/
│   └── BRD.md                 <- Business Requirements Document
├── data/
│   ├── raw/                   <- synthetic source CSVs
│   └── processed/             <- cleaned CSVs (load these into MySQL)
├── scripts/
│   ├── generate_data.py       <- creates the synthetic dataset
│   └── clean_data.py          <- Step 5: data cleaning & transformation
├── sql/
│   ├── 01_schema.sql          <- run first: creates DB + tables
│   └── 02_analysis_queries.sql<- EDA, root cause, benchmarking queries
└── dashboard/                 <- put your .pbix file here
```

## How to Run This Project End-to-End

### Step 1 — Generate / refresh the data
```
cd scripts
python generate_data.py     # creates data/raw/*.csv
python clean_data.py        # creates data/processed/*.csv
```

### Step 2 — Load into MySQL
1. Open MySQL Workbench, connect with your `root` login.
2. Open and run `sql/01_schema.sql` (creates the `airline_performance`
   database and all tables).
3. For each table, use **Table Data Import Wizard** (right-click the
   table → Table Data Import Wizard) and import the matching file from
   `data/processed/`. Map columns as noted in the comments in
   `01_schema.sql`.

### Step 3 — Run the analysis queries
Open `sql/02_analysis_queries.sql` in Workbench and run each section —
they're labelled by BA lifecycle step (EDA, Root Cause, Benchmarking,
Route Analysis, Scorecard) so you can screenshot results directly into
your report.

### Step 4 — Build the Power BI dashboard
Connect Power BI Desktop to the same MySQL database (or import the
CSVs directly) and build these pages:
1. **Executive Summary** — overall OTP, cancellation %, trend line
2. **Airline Comparison** — bar chart ranking airlines by OTP/score
3. **Root Cause** — delay reason breakdown, by airline
4. **Route & Airport** — worst routes/airports, time-of-day heatmap
5. **Recommendations** — text/callout page summarizing findings

### Step 5 — Write up recommendations
Use the query results to fill in Section 9/10 of your final report:
which airline/route/reason to prioritize, and the expected impact of
fixing it.

### Step 6 — Push to GitHub
```
git init
git add .
git commit -m "Airline performance BA project"
git remote add origin <your-repo-url>
git push -u origin main
```
This becomes your portfolio proof — link it on your resume/LinkedIn.

## Data Disclosure

The datasets in `data/raw/` are **synthetically generated** to follow
realistic DGCA-style patterns (see `docs/BRD.md` Section 7 for why, and
how this is disclosed in the report). Swap in real DGCA-extracted data
later without changing any downstream script — just keep the same
column names.
