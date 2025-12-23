CREATE OR REPLACE TABLE silver_events AS
SELECT 
  event_id,
  user_id,
  LOWER(event_type) as event_type,
  CAST(event_time AS timestamp) as event_time,
  device,
  country
FROM bronze_events
where user_id is not NULL