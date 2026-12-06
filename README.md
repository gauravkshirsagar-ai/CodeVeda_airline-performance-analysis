# ✈️ Indian Airline On-Time Performance & Business Analysis

\<p align="center">   \<b>End-to-End Business Analyst Project | Python • MySQL • Power BI\</b> \</p>

\<p align="center">   An end-to-end analysis of airline operational performance, flight delays, cancellations, route efficiency, and passenger reliability across major Indian airlines. \</p>

---

## 📌 Project Overview

This project focuses on analyzing the operational performance of major Indian airlines from **2023 to 2026 (Year-to-Date)**.

The objective is to understand airline punctuality, identify major causes of flight delays, compare airline performance, and generate actionable business recommendations to improve operational efficiency and passenger experience.

The project follows an end-to-end Business Analyst workflow, covering data generation, data cleaning, SQL analysis, KPI development, dashboard creation, and business recommendations.

**Airlines Covered:**

- IndiGo
- Air India
- Akasa Air
- SpiceJet

> **Data Transparency:** The datasets used in this project are synthetically generated to represent realistic airline performance patterns. They are not official flight-level records from DGCA. This approach demonstrates the complete analytics workflow while clearly distinguishing simulated data from real-world data.

---

## 🎯 Project Objectives

- Analyze airline on-time performance (OTP).
- Measure flight cancellation rates.
- Compare operational performance across airlines.
- Identify seasonal trends affecting flight delays.
- Analyze delay reasons and route-level performance.
- Study the relationship between ticket fares and airline reliability.
- Build an interactive Power BI dashboard.
- Provide data-driven recommendations for operational improvement.

---

## 🛠️ Technologies & Tools

| Technology   | Purpose                                            |
| ------------ | -------------------------------------------------- |
| Python       | Data generation, cleaning and transformation       |
| MySQL        | Database management and SQL analysis               |
| Power BI     | Interactive dashboard and visualization            |
| SQL          | KPI calculations, EDA and performance benchmarking |
| CSV          | Raw and processed datasets                         |
| Git & GitHub | Version control and project documentation          |

**Python Libraries:** Standard Python libraries including `csv`, `random`, and `datetime`.

---

## 📂 Project Structure

```text
airline-performance-analysis/
│
├── .vscode/
│
└── airline-performance-project/
    │
    ├── README.md
    │
    ├── docs/
    │   ├── BRD.md
    │   └── image.png
    │
    ├── data/
    │   ├── raw/
    │   │   ├── airline_monthly_performance.csv
    │   │   ├── flight_level.csv
    │   │   ├── airport_route.csv
    │   │   ├── passenger_value.csv
    │   │   ├── weather_daily.csv
    │   │   └── passenger_complaints.csv
    │   │
    │   └── processed/
    │       ├── airline_monthly_performance_clean.csv
    │       ├── flight_level_clean.csv
    │       ├── airport_route_clean.csv
    │       ├── passenger_value_clean.csv
    │       ├── weather_daily_clean.csv
    │       └── passenger_complaints_clean.csv
    │
    ├── scripts/
    │   ├── generate_data.py
    │   └── clean_data.py
    │
    ├── sql/
    │   ├── 01_schema.sql
    │   ├── 02_analysis_queries.sql
    │   └── 02_analysis_queries 1.sql
    │
    └── dashboard/
        └── airline project.pbix
```

---

## 🔍 Project Workflow

### 1. Data Generation – Python

Generated six synthetic datasets covering different aspects of airline operations:

- Monthly airline performance
- Individual flight-level information
- Airport and route performance
- Passenger fare and reliability information
- Daily weather conditions
- Passenger complaints

### 2. Data Cleaning & Transformation – Python

Performed data preprocessing activities:

- Standardized airline names.
- Handled missing values.
- Removed duplicate flight records.
- Converted data into appropriate formats.
- Created delay categories.
- Extracted day-of-week information.
- Created weekend indicators.
- Generated cleaned CSV files for analysis.

### 3. Database Design – MySQL

Created a structured MySQL database named `airline_performance`.

Activities included:

- Database and table creation.
- Importing processed datasets.
- Organizing airline performance data.
- Preparing structured data for business analysis.

### 4. SQL Analysis

Performed business analysis using SQL queries:

- Overall airline OTP calculation.
- Cancellation rate analysis.
- Year-wise performance trends.
- Monthly performance trends.
- Airline-wise performance ranking.
- Competitor benchmarking.
- Route and airport performance analysis.
- Delay-related analysis.

### 5. Power BI Dashboard

Developed a Power BI dashboard to present airline performance insights in an easy-to-understand visual format.

Dashboard file: `dashboard/airline project.pbix`

---

## 📊 Key Performance Indicators (KPIs)

| KPI                         | Description                               |
| --------------------------- | ----------------------------------------- |
| On-Time Performance (OTP %) | Percentage of flights operating on time   |
| Cancellation Rate (%)       | Percentage of cancelled flights           |
| Total Flights               | Total number of flights operated          |
| Average Delay               | Average delay duration in minutes         |
| Route OTP (%)               | On-time performance for individual routes |
| Reliability Score           | Weighted airline reliability indicator    |
| Performance Score           | Combined operational performance score    |

**KPI Formulas:**

**On-Time Performance**

```text
OTP (%) = (On-Time Flights / Total Flights) × 100
```

**Cancellation Rate**

```text
Cancellation (%) = (Cancelled Flights / Total Flights) × 100
```

---

## 📈 Business Questions Answered

1. Which airline has the highest on-time performance?
2. Which airline has the highest cancellation rate?
3. How does airline performance change over time?
4. Which months experience more operational disruptions?
5. What are the major reasons behind flight delays?
6. Which routes have comparatively lower on-time performance?
7. Is there a relationship between airline fares and reliability?
8. What improvements can airlines make to enhance operational efficiency?

---

## 💡 Business Insights & Recommendations

The project is designed to identify actionable insights such as:

- Compare airline punctuality to identify operational leaders and lagging performers.
- Monitor monsoon and winter periods for seasonal disruptions.
- Investigate weather, ATC, technical, and operational delay categories.
- Identify routes requiring better scheduling and resource allocation.
- Use passenger complaints to identify areas affecting customer experience.
- Improve operational planning using airline performance trends.

*Note: Findings generated from this project are based on synthetic data and should not be interpreted as verified real-world airline rankings.*

---

## 🚀 How to Run the Project

### Prerequisites

Install or configure:

- Python 3.x
- MySQL Server
- MySQL Workbench
- Power BI Desktop

### Step 1: Clone the Repository

```bash
git clone https://github.com/gauravkshirsagar-ai/airline-performance-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd airline-performance-analysis/airline-performance-project
```

### Step 3: Configure Python Script Paths

Before running the scripts, update the `OUT_DIR`, `RAW_DIR`, and `PROC_DIR` paths in the Python files.

The current scripts contain environment-specific paths under `/home/claude/`. Replace these with paths pointing to your local `airline-performance-project/data/` folders.

### Step 4: Generate the Datasets

```bash
python scripts/generate_data.py
```

### Step 5: Clean the Datasets

```bash
python scripts/clean_data.py
```

### Step 6: Set Up MySQL

1. Open MySQL Workbench.
2. Connect to your MySQL server.
3. Execute `sql/01_schema.sql`.
4. Import the cleaned CSV files from `data/processed/` into their corresponding tables.

### Step 7: Execute SQL Analysis

Open and execute:

```text
sql/02_analysis_queries.sql
```

### Step 8: Open Power BI Dashboard

Open the following file using Power BI Desktop:

```text
dashboard/airline project.pbix
```

Configure the data source if required.

---

## 📁 Important Project Files

| File                      | Description                          |
| ------------------------- | ------------------------------------ |
| `generate_data.py`        | Generates synthetic airline datasets |
| `clean_data.py`           | Cleans and transforms raw datasets   |
| `01_schema.sql`           | Creates the MySQL database schema    |
| `02_analysis_queries.sql` | Contains business analysis queries   |
| `BRD.md`                  | Business Requirements Document       |
| `airline project.pbix`    | Power BI dashboard                   |

---

## 📚 Skills Demonstrated

- Data Analysis
- Data Cleaning & Preprocessing
- Python Programming
- SQL Query Writing
- MySQL Database Management
- Business Intelligence
- Power BI Dashboard Development
- KPI Development
- Exploratory Data Analysis (EDA)
- Business Requirements Documentation
- Data-Driven Decision Making
- Business Insights & Recommendations

---

## 🔮 Future Improvements

- Integrate verified real-world airline performance data.
- Automate data extraction and refresh workflows.
- Add advanced delay prediction models.
- Develop airport-level operational dashboards.
- Include real-time flight tracking data where available.
- Improve dashboard interactivity and reporting.

---

## 👨‍💻 Author

**Gaurav Kshirsagar**

Aspiring Data Analyst | Business Analyst

- GitHub: [gauravkshirsagar-ai](https://github.com/gauravkshirsagar-ai)
- Project Repository: [Airline Performance Analysis](https://github.com/gauravkshirsagar-ai/airline-performance-analysis)

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Thank you for visiting!**
