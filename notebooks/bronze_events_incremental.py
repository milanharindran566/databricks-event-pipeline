"""
Bronze Layer - Raw Event Ingestion

Purpose:
- Simulates ingestion of raw application event logs
- Stores data in Delta Lake as an append-only Bronze table
- Preserves raw data for reprocessing and auditability
"""

from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [
    (1, 101, "LOGIN",  "2024-01-01 09:00:00", "mobile", "IN"),
    (2, 101, "CLICK",  "2024-01-01 09:05:00", "mobile", "IN"),
    (3, 102, "LOGIN",  "2024-01-01 09:10:00", "web",    "US"),
    (4, 102, "LOGOUT", "2024-01-01 09:30:00", "web",    "US"),
    (5, 103, "LOGIN",  "2024-01-02 09:00:00", "web",    "IN"),
    (6, 101, "CLICK",  "2024-01-02 09:10:00", "mobile", "IN"),
    (7, 104, "LOGIN",  "2024-01-02 09:20:00", "web",    "US"),
    (8, 103, "CLICK",  "2024-01-02 09:25:00", "mobile", "IN"),
    (9, 105, "LOGIN",  "2024-01-02 10:00:00", "web",    "UK"),
    (10, 101, "LOGOUT","2024-01-02 10:05:00", "mobile", "IN"),
    (11, 106, "LOGIN", "2024-01-03 08:45:00", "web",    "IN"),
    (12, 106, "CLICK", "2024-01-03 08:50:00", "web",    "IN"),
    (13, 107, "LOGIN", "2024-01-03 09:00:00", "mobile", "US"),
    (14, 108, "CLICK", "2024-01-03 09:10:00", "mobile", "US"),
    (15, 107, "LOGOUT","2024-01-03 09:30:00", "mobile", "US"),
    (16, None,"CLICK", "2024-01-03 09:40:00", "web",    "IN"),
    (17, 109, "LOGIN", "2024-01-03 10:00:00", "web",    "CA")
]

columns = [
    "event_id",
    "user_id",
    "event_type",
    "event_time",
    "device",
    "country"
]

bronze_df = spark.createDataFrame(data, columns)
bronze_df.write.format("delta") \
    .mode("append") \
    .saveAsTable("bronze_events")
