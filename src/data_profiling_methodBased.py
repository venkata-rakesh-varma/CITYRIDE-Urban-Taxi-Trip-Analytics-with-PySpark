from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, count, when, sum, min, max,
    current_timestamp
)

spark = SparkSession.builder \
    .appName("CityRide Data Profiling") \
    .getOrCreate()

trip_path = "../data/raw/yellow_tripdata_2026-10.parquet"

trips_df = spark.read.parquet(trip_path)

null_counts = trips_df.select([
    sum(
        when(col(c).isNull(), 1).otherwise(0)
    ).alias(c)
    for c in trips_df.columns
])

null_counts.show(truncate=False)

total_records = trips_df.count()

distinct_records = trips_df.dropDuplicates().count()

duplicate_records = total_records - distinct_records

print("Total Records:", total_records)
print("Distinct Records:", distinct_records)
print("Duplicate Records:", duplicate_records)

invalid_distance = trips_df.filter(
    (col("trip_distance").isNull()) |
    (col("trip_distance") <= 0)
)

print("Invalid Distance Records:", invalid_distance.count())

invalid_passengers = trips_df.filter(
    (col("passenger_count").isNull()) |
    (col("passenger_count") <= 0) |
    (col("passenger_count") > 6)
)

print("Invalid Passenger Records:", invalid_passengers.count())

invalid_fares = trips_df.filter(
    (col("fare_amount").isNull()) |
    (col("fare_amount") <= 0)
)

print("Invalid Fare Records:", invalid_fares.count())

invalid_timestamps = trips_df.filter(
    (col("tpep_pickup_datetime").isNull()) |
    (col("tpep_dropoff_datetime").isNull()) |
    (col("tpep_dropoff_datetime") <= col("tpep_pickup_datetime"))
)

print("Invalid Timestamp Records:", invalid_timestamps.count())

invalid_locations = trips_df.filter(
    (col("PULocationID").isNull()) |
    (col("DOLocationID").isNull())
)

print("Invalid Location Records:", invalid_locations.count())