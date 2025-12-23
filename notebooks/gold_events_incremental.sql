CREATE TABLE IF NOT EXISTS gold_daily_events (
    event_date DATE,
    event_type STRING,
    event_count BIGINT
);

-- Gold Layer - Analytics Aggregations
-- Purpose:
-- Creates daily event metrics grouped by event type
-- Optimized for reporting and downstream analytics

INSERT INTO gold_daily_events
SELECT
    DATE(event_time) AS event_date,
    event_type,
    COUNT(*) AS event_count
FROM silver_events
GROUP BY DATE(event_time), event_type;
