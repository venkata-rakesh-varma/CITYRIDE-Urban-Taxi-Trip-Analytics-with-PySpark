
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide Final Validation") \
    .getOrCreate()

# Read datasets
raw_df = spark.read.parquet(
    "../data/raw/yellow_tripdata_2026-10.parquet"
)

cleaned_df = spark.read.parquet(
    "../data/processed/cleaned_trips"
)

joined_df = spark.read.parquet(
    "../data/curated/joined_trips"
)

zones_df = spark.read.csv(
    "../data/raw/taxi_zone_lookup.csv",
    header=True,
    inferSchema=True
)

raw_df.createOrReplaceTempView("raw_trips")
cleaned_df.createOrReplaceTempView("cleaned_trips")
joined_df.createOrReplaceTempView("joined_trips")
zones_df.createOrReplaceTempView("zones")


# 1. Compare record counts
print("\n1. RECORD COUNT VALIDATION")

spark.sql("""
    SELECT 'Raw' AS dataset, COUNT(*) AS records
    FROM raw_trips

    UNION ALL

    SELECT 'Cleaned', COUNT(*)
    FROM cleaned_trips

    UNION ALL

    SELECT 'Joined', COUNT(*)
    FROM joined_trips
""").show()


# 2. Check whether the join changed record count
print("\n2. JOIN VALIDATION")

spark.sql("""
    SELECT
        (SELECT COUNT(*) FROM cleaned_trips) AS cleaned_count,
        (SELECT COUNT(*) FROM joined_trips) AS joined_count
""").show()


# 3. Check duplicate zone IDs
print("\n3. ZONE LOOKUP DUPLICATE CHECK")

spark.sql("""
    SELECT
        LocationID,
        COUNT(*) AS occurrences
    FROM zones
    GROUP BY LocationID
    HAVING COUNT(*) > 1
""").show()


# 4. Check unmatched locations
print("\n4. UNMATCHED LOCATION CHECK")

spark.sql("""
    SELECT
        SUM(CASE WHEN pickup_zone IS NULL
                 THEN 1 ELSE 0 END) AS unmatched_pickup,
        SUM(CASE WHEN dropoff_zone IS NULL
                 THEN 1 ELSE 0 END) AS unmatched_dropoff
    FROM joined_trips
""").show()


# 5. Check cleaned records for invalid conditions
print("\n5. CLEANED DATA QUALITY CHECK")

spark.sql("""
    SELECT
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
            WHEN tpep_pickup_datetime IS NULL
              OR tpep_dropoff_datetime IS NULL
              OR tpep_dropoff_datetime <= tpep_pickup_datetime
            THEN 1 ELSE 0
        END) AS invalid_timestamps

    FROM cleaned_trips
""").show()


# 6. Reload exported Parquet data
print("\n6. EXPORTED PARQUET VALIDATION")

exported_df = spark.read.parquet(
    "../output/parquet/top_pickup_zones"
)

exported_df.createOrReplaceTempView("exported_zones")

spark.sql("""
    SELECT COUNT(*) AS exported_records
    FROM exported_zones
""").show()

print("\nFinal validation completed!")

spark.stop()
