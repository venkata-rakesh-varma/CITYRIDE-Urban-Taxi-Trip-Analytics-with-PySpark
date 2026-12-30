
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide Advanced Analysis") \
    .getOrCreate()


# ==========================================
# QUESTION 6: RANK PICKUP ZONES WITHIN BOROUGH
# ==========================================

# Read joined cleaned data
trips_df = spark.read.parquet(
    "../data/curated/joined_trips"
)

trips_df.createOrReplaceTempView("trips")

print("\nQUESTION 6: TOP PICKUP ZONES WITHIN EACH BOROUGH")

zone_ranking = spark.sql("""
    WITH zone_counts AS (
        SELECT
            pickup_borough,
            pickup_zone,
            COUNT(*) AS total_trips
        FROM trips
        WHERE pickup_borough IS NOT NULL
          AND pickup_zone IS NOT NULL
        GROUP BY pickup_borough, pickup_zone
    ),

    zone_rankings AS (
        SELECT
            pickup_borough,
            pickup_zone,
            total_trips,

            RANK() OVER (
                PARTITION BY pickup_borough
                ORDER BY total_trips DESC
            ) AS zone_rank

        FROM zone_counts
    )

    SELECT *
    FROM zone_rankings
    WHERE zone_rank <= 5
    ORDER BY pickup_borough, zone_rank
""")

zone_ranking.show(truncate=False)

# Save ranking results
zone_ranking.write \
    .mode("overwrite") \
    .parquet("../data/curated/zone_ranking")


# ==========================================
# QUESTION 7: DATA QUALITY ANALYSIS
# ==========================================

# Read original raw dataset
raw_df = spark.read.parquet(
    "../data/raw/yellow_tripdata_2026-10.parquet"
)

raw_df.createOrReplaceTempView("raw_trips")

print("\nQUESTION 7: DATA QUALITY ANALYSIS")

spark.sql("""
    SELECT
        COUNT(*) AS total_records,

        SUM(CASE
            WHEN tpep_pickup_datetime IS NULL
            THEN 1 ELSE 0
        END) AS missing_pickup_time,

        SUM(CASE
            WHEN tpep_dropoff_datetime IS NULL
            THEN 1 ELSE 0
        END) AS missing_dropoff_time,

        SUM(CASE
            WHEN tpep_pickup_datetime IS NOT NULL
             AND tpep_dropoff_datetime IS NOT NULL
             AND tpep_dropoff_datetime <= tpep_pickup_datetime
            THEN 1 ELSE 0
        END) AS invalid_duration,

        SUM(CASE
            WHEN trip_distance IS NULL OR trip_distance <= 0
            THEN 1 ELSE 0
        END) AS invalid_distance,

        SUM(CASE
            WHEN passenger_count IS NULL
              OR passenger_count <= 0
              OR passenger_count > 6
            THEN 1 ELSE 0
        END) AS invalid_passengers,

        SUM(CASE
            WHEN fare_amount IS NULL OR fare_amount <= 0
            THEN 1 ELSE 0
        END) AS invalid_fares,

        SUM(CASE
            WHEN PULocationID IS NULL
              OR DOLocationID IS NULL
            THEN 1 ELSE 0
        END) AS missing_locations

    FROM raw_trips
""").show(truncate=False)


# ==========================================
# ADDITIONAL: CHECK UNMATCHED ZONE IDs
# ==========================================

print("\nADDITIONAL: UNMATCHED LOCATION IDs")

zones_df = spark.read.csv(
    "../data/raw/taxi_zone_lookup.csv",
    header=True,
    inferSchema=True
)

zones_df.createOrReplaceTempView("zones")

spark.sql("""
    SELECT
        COUNT(*) AS unmatched_pickup_locations
    FROM raw_trips t
    LEFT JOIN zones z
        ON t.PULocationID = z.LocationID
    WHERE t.PULocationID IS NOT NULL
      AND z.LocationID IS NULL
""").show()

spark.sql("""
    SELECT
        COUNT(*) AS unmatched_dropoff_locations
    FROM raw_trips t
    LEFT JOIN zones z
        ON t.DOLocationID = z.LocationID
    WHERE t.DOLocationID IS NOT NULL
      AND z.LocationID IS NULL
""").show()


print("\nAdvanced analysis completed successfully!")

spark.stop()
