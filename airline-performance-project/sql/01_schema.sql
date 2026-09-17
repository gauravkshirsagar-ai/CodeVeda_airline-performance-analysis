-- =====================================================================
-- 01_schema.sql
-- Creates the database and tables for the Airline Performance project.
-- Run this FIRST in MySQL Workbench, then load the cleaned CSVs from
-- data/processed/ into these tables (Table Data Import Wizard, or
-- LOAD DATA INFILE if local_infile is enabled).
-- =====================================================================

CREATE DATABASE IF NOT EXISTS airline_performance;
USE airline_performance;

DROP TABLE IF EXISTS airline_monthly_performance;
CREATE TABLE airline_monthly_performance (
    airline              VARCHAR(50),
    report_date          DATE,
    year                 INT,
    month                INT,
    flights_operated     INT,
    on_time_flights      INT,
    delayed_flights      INT,
    cancelled_flights    INT,
    otp_pct              DECIMAL(5,2),
    cancellation_pct     DECIMAL(5,2)
);

DROP TABLE IF EXISTS flight_level;
CREATE TABLE flight_level (
    flight_number        VARCHAR(15),
    airline              VARCHAR(50),
    flight_date           DATE,
    origin                VARCHAR(5),
    origin_city           VARCHAR(50),
    destination           VARCHAR(5),
    destination_city      VARCHAR(50),
    scheduled_departure   VARCHAR(10),
    actual_departure      VARCHAR(20),
    scheduled_arrival     VARCHAR(10),
    actual_arrival        VARCHAR(10),
    delay_minutes         INT NULL,
    delay_reason          VARCHAR(50),
    status                VARCHAR(15),
    delay_bucket          VARCHAR(20),
    day_of_week           VARCHAR(15),
    is_weekend            TINYINT
);

DROP TABLE IF EXISTS airport_route;
CREATE TABLE airport_route (
    origin               VARCHAR(5),
    destination          VARCHAR(5),
    route                VARCHAR(15),
    total_flights        INT,
    on_time_flights      INT,
    delayed_flights      INT,
    cancelled_flights    INT,
    route_otp_pct        DECIMAL(5,2)
);

DROP TABLE IF EXISTS passenger_value;
CREATE TABLE passenger_value (
    airline                     VARCHAR(50),
    year                        INT,
    avg_fare_inr                INT,
    avg_travel_time_min         INT,
    avg_otp_pct                 DECIMAL(5,2),
    avg_cancellation_pct        DECIMAL(5,2),
    reliability_score_out_of_10 DECIMAL(4,2)
);

DROP TABLE IF EXISTS weather_daily;
CREATE TABLE weather_daily (
    weather_date         DATE,
    airport               VARCHAR(5),
    city                  VARCHAR(50),
    weather_condition     VARCHAR(30),
    disruption_flag       TINYINT
);

DROP TABLE IF EXISTS passenger_complaints;
CREATE TABLE passenger_complaints (
    airline                 VARCHAR(50),
    year                    INT,
    month                   INT,
    complaints_count        INT,
    top_complaint_category  VARCHAR(50)
);

 SELECT COUNT(*) FROM airline_monthly_performance








-- NOTE: CSV column names use "date"/"year"/"month" etc. When importing via
-- Workbench's wizard, map "date" -> report_date / flight_date and
-- "year" -> year as shown above (MySQL reserves DATE as a type, not
-- identifier, so it works either way -- renamed here for clarity only).
