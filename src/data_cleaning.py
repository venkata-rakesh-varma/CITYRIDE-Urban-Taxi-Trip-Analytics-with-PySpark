
from pyspark.sql import SparkSession
import os

os.environ["HADOOP_HOME"] = "C:\\hadoop"
os.environ["PATH"] += os.pathsep + "C:\\hadoop\\bin"
spark = SparkSession.builder \
    .appName("CityRide Data Cleaning") \
    .getOrCreate()

# Read raw taxi data
trips_df = spark.read.parquet(
    "../data/raw/yellow_tripdata_2026-10.parquet"
)

# Create temporary SQL view
trips_df.createOrReplaceTempView("trips")

# Step 1: Remove duplicate records
cleaned_df = spark.sql("""
    SELECT DISTINCT *
    FROM trips
""")

cleaned_df.createOrReplaceTempView("trips_deduplicated")

# Step 2: Remove records with missing or invalid values
valid_df = spark.sql("""
    SELECT *
    FROM trips_deduplicated
    WHERE tpep_pickup_datetime IS NOT NULL
      AND tpep_dropoff_datetime IS NOT NULL
      AND tpep_dropoff_datetime > tpep_pickup_datetime
      AND trip_distance IS NOT NULL
      AND trip_distance > 0
      AND passenger_count BETWEEN 1 AND 6
      AND fare_amount > 0
      AND PULocationID IS NOT NULL
      AND DOLocationID IS NOT NULL
""")

valid_df.createOrReplaceTempView("valid_trips")

# Step 3: Create new analytical columns
transformed_df = spark.sql("""
    SELECT *,
        TO_DATE(tpep_pickup_datetime) AS pickup_date,
        HOUR(tpep_pickup_datetime) AS pickup_hour,
        DAYOFWEEK(tpep_pickup_datetime) AS pickup_day,
        ROUND(
            (UNIX_TIMESTAMP(tpep_dropoff_datetime)
            - UNIX_TIMESTAMP(tpep_pickup_datetime)) / 60,
            2
        ) AS trip_duration_minutes
    FROM valid_trips
""")

# Step 4: Display cleaned data
transformed_df.createOrReplaceTempView("cleaned_trips")

print("Cleaned data sample:")
spark.sql("""
    SELECT *
    FROM cleaned_trips
    LIMIT 10
""").show(truncate=False)

# Step 5: Compare record counts
print("Original records:", trips_df.count())
print("Cleaned records:", transformed_df.count())

# Step 6: Save processed data
transformed_df.write \
    .mode("overwrite") \
    .parquet("../data/processed/cleaned_trips")

print("Cleaned data successfully saved!")

spark.stop()
