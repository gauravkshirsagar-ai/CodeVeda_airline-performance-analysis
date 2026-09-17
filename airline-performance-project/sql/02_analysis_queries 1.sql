-- =====================================================================
-- 02_analysis_queries.sql
-- Business Analysis queries -> Steps 6 to 10 of the BA lifecycle.
-- Each query is labelled with the report section it feeds.
-- =====================================================================

USE airline_performance;

-- ---------------------------------------------------------------------
-- STEP 6: EXPLORATORY DATA ANALYSIS
-- ---------------------------------------------------------------------

-- 6.1 Overall OTP and Cancellation Rate (all airlines, all years)
SELECT
    ROUND(SUM(on_time_flights) / SUM(flights_operated) * 100, 2) AS overall_otp_pct,
    ROUND(SUM(cancelled_flights) / SUM(flights_operated) * 100, 2) AS overall_cancellation_pct,
    SUM(flights_operated) AS total_flights
FROM airline_monthly_performance;

-- 6.2 Yearly OTP trend
SELECT year,
       ROUND(SUM(on_time_flights) / SUM(flights_operated) * 100, 2) AS otp_pct,
       ROUND(SUM(cancelled_flights) / SUM(flights_operated) * 100, 2) AS cancellation_pct
FROM airline_monthly_performance
GROUP BY year
ORDER BY year;

-- 6.3 Monthly trend (spot the monsoon / winter dip)
SELECT month,
       ROUND(AVG(otp_pct), 2) AS avg_otp_pct,
       ROUND(AVG(cancellation_pct), 2) AS avg_cancellation_pct
FROM airline_monthly_performance
GROUP BY month
ORDER BY month;

-- ---------------------------------------------------------------------
-- STEP 9: COMPETITOR BENCHMARKING
-- ---------------------------------------------------------------------

-- 9.1 Airline-wise overall performance ranking
SELECT airline,
       ROUND(SUM(on_time_flights) / SUM(flights_operated) * 100, 2) AS otp_pct,
       ROUND(SUM(cancelled_flights) / SUM(flights_operated) * 100, 2) AS cancellation_pct,
       SUM(flights_operated) AS total_flights
FROM airline_monthly_performance
GROUP BY airline
ORDER BY otp_pct DESC;

-- 9.2 Head-to-head, same year comparison (edit @year as needed)
SET @year = 2025;
SELECT airline, otp_pct, cancellation_pct
FROM (
    SELECT airline,
           ROUND(SUM(on_time_flights) / SUM(flights_operated) * 100, 2) AS otp_pct,
           ROUND(SUM(cancelled_flights) / SUM(flights_operated) * 100, 2) AS cancellation_pct
    FROM airline_monthly_performance
    WHERE year = @year
    GROUP BY airline
) t
ORDER BY otp_pct DESC;

-- ---------------------------------------------------------------------
-- STEP 8: ROOT CAUSE ANALYSIS (flight-level delay reasons)
-- ---------------------------------------------------------------------

-- 8.1 Delay reason breakdown (overall)
SELECT delay_reason,
       COUNT(*) AS flight_count,
       ROUND(AVG(delay_minutes), 1) AS avg_delay_minutes,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM flight_level WHERE status = 'Delayed'), 2) AS pct_of_all_delays
FROM flight_level
WHERE status = 'Delayed'
GROUP BY delay_reason
ORDER BY flight_count DESC;

-- 8.2 Delay reason breakdown BY AIRLINE (who struggles with what)
SELECT airline, delay_reason, COUNT(*) AS flight_count
FROM flight_level
WHERE status = 'Delayed'
GROUP BY airline, delay_reason
ORDER BY airline, flight_count DESC;

-- 8.3 Delay severity buckets
SELECT delay_bucket, COUNT(*) AS flight_count
FROM flight_level
GROUP BY delay_bucket
ORDER BY FIELD(delay_bucket, 'On Time','0-15 min','16-60 min','1-3 hrs','3+ hrs','N/A (Cancelled)');

-- ---------------------------------------------------------------------
-- STEP 10: AIRPORT / ROUTE ANALYSIS
-- ---------------------------------------------------------------------

-- 10.1 Worst-performing routes (min 20 flights to be statistically meaningful)
SELECT route, total_flights, route_otp_pct, cancelled_flights
FROM airport_route
WHERE total_flights >= 20
ORDER BY route_otp_pct ASC
LIMIT 10;

-- 10.2 Worst-performing origin airports
SELECT origin,
       SUM(total_flights) AS total_flights,
       ROUND(SUM(on_time_flights) / SUM(total_flights) * 100, 2) AS airport_otp_pct
FROM airport_route
GROUP BY origin
ORDER BY airport_otp_pct ASC;

-- 10.3 Time-of-day delay pattern
SELECT
    CASE
        WHEN CAST(SUBSTRING_INDEX(scheduled_departure, ':', 1) AS UNSIGNED) BETWEEN 5 AND 11 THEN 'Morning (5-11)'
        WHEN CAST(SUBSTRING_INDEX(scheduled_departure, ':', 1) AS UNSIGNED) BETWEEN 12 AND 16 THEN 'Afternoon (12-16)'
        WHEN CAST(SUBSTRING_INDEX(scheduled_departure, ':', 1) AS UNSIGNED) BETWEEN 17 AND 21 THEN 'Evening (17-21)'
        ELSE 'Night (22-4)'
    END AS time_slot,
    COUNT(*) AS total_flights,
    SUM(CASE WHEN status = 'Delayed' THEN 1 ELSE 0 END) AS delayed_flights,
    ROUND(SUM(CASE WHEN status = 'Delayed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS delay_pct
FROM flight_level
GROUP BY time_slot
ORDER BY delay_pct DESC;

-- ---------------------------------------------------------------------
-- STEP 11: PASSENGER VALUE ANALYSIS
-- ---------------------------------------------------------------------

-- 11.1 Fare vs reliability trade-off (does cheaper = less reliable?)
SELECT airline, year, avg_fare_inr, avg_otp_pct, reliability_score_out_of_10
FROM passenger_value
ORDER BY year, reliability_score_out_of_10 DESC;

-- ---------------------------------------------------------------------
-- STEP 13: OVERALL AIRLINE PERFORMANCE SCORE (weighted scorecard)
-- Weights: OTP 40%, Cancellation (inverted) 30%, Reliability 30%
-- ---------------------------------------------------------------------
SELECT
    apm.airline,
    ROUND(SUM(apm.on_time_flights) / SUM(apm.flights_operated) * 100, 2) AS otp_pct,
    ROUND(SUM(apm.cancelled_flights) / SUM(apm.flights_operated) * 100, 2) AS cancellation_pct,
    ROUND(AVG(pv.reliability_score_out_of_10), 2) AS avg_reliability_score,
    ROUND(
        (SUM(apm.on_time_flights) / SUM(apm.flights_operated) * 100) * 0.4 +
        (100 - SUM(apm.cancelled_flights) / SUM(apm.flights_operated) * 100) * 0.3 +
        (AVG(pv.reliability_score_out_of_10) * 10) * 0.3
    , 2) AS overall_performance_score
FROM airline_monthly_performance apm
JOIN passenger_value pv ON pv.airline = apm.airline AND pv.year = apm.year
GROUP BY apm.airline
ORDER BY overall_performance_score DESC;

select* from airline_monthly_performance;

SELECT * FROM passenger_value;
