from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide SQL Data Profiling") \
    .getOrCreate()

# Read taxi trip data
trips_df = spark.read.parquet("../data/raw/yellow_tripdata_2026-10.parquet")

# Create SQL temporary view
trips_df.createOrReplaceTempView("trips")

# 1. Total number of records
spark.sql("""
    SELECT COUNT(*) AS total_records
    FROM trips
""").show()

# 2. Check NULL values
spark.sql("""
    SELECT
        COUNT(*) AS total_records,
        SUM(CASE WHEN VendorID IS NULL THEN 1 ELSE 0 END) AS null_vendor,
        SUM(CASE WHEN tpep_pickup_datetime IS NULL THEN 1 ELSE 0 END) AS null_pickup,
        SUM(CASE WHEN tpep_dropoff_datetime IS NULL THEN 1 ELSE 0 END) AS null_dropoff,
        SUM(CASE WHEN passenger_count IS NULL THEN 1 ELSE 0 END) AS null_passenger,
        SUM(CASE WHEN trip_distance IS NULL THEN 1 ELSE 0 END) AS null_distance,
        SUM(CASE WHEN PULocationID IS NULL THEN 1 ELSE 0 END) AS null_pickup_location,
        SUM(CASE WHEN DOLocationID IS NULL THEN 1 ELSE 0 END) AS null_dropoff_location,
        SUM(CASE WHEN fare_amount IS NULL THEN 1 ELSE 0 END) AS null_fare
    FROM trips
""").show()

# 3. Check duplicate records
spark.sql("""
    SELECT COUNT(*) - COUNT(DISTINCT record_hash) AS duplicate_records
    FROM (
        SELECT *, sha2(to_json(struct(*)), 256) AS record_hash
        FROM trips
    )
""").show()

# 4. Check invalid trip distances
spark.sql("""
    SELECT COUNT(*) AS invalid_distance_records
    FROM trips
    WHERE trip_distance IS NULL OR trip_distance <= 0
""").show()

# 5. Check invalid passenger counts
spark.sql("""
    SELECT COUNT(*) AS invalid_passenger_records
    FROM trips
    WHERE passenger_count IS NULL
       OR passenger_count <= 0
       OR passenger_count > 6
""").show()

# 6. Check invalid fares
spark.sql("""
    SELECT COUNT(*) AS invalid_fare_records
    FROM trips
    WHERE fare_amount IS NULL OR fare_amount <= 0
""").show()

# 7. Check invalid timestamps
spark.sql("""
    SELECT COUNT(*) AS invalid_timestamp_records
    FROM trips
    WHERE tpep_pickup_datetime IS NULL
       OR tpep_dropoff_datetime IS NULL
       OR tpep_dropoff_datetime <= tpep_pickup_datetime
""").show()

# 8. Check missing location IDs
spark.sql("""
    SELECT COUNT(*) AS invalid_location_records
    FROM trips
    WHERE PULocationID IS NULL
       OR DOLocationID IS NULL
""").show()

spark.stop()