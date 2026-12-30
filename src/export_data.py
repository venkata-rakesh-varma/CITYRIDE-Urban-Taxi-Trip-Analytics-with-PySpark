
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide Export Analysis") \
    .getOrCreate()

# Read joined dataset
trips_df = spark.read.parquet(
    "../data/curated/joined_trips"
)

trips_df.createOrReplaceTempView("trips")


# 1. Top pickup zones
top_pickup_zones = spark.sql("""
    SELECT
        pickup_borough,
        pickup_zone,
        COUNT(*) AS total_trips
    FROM trips
    WHERE pickup_zone IS NOT NULL
    GROUP BY pickup_borough, pickup_zone
    ORDER BY total_trips DESC
    LIMIT 10
""")

top_pickup_zones.createOrReplaceTempView("top_pickup_zones")


# 2. Demand by hour
hourly_demand = spark.sql("""
    SELECT
        pickup_hour,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_hour
    ORDER BY pickup_hour
""")

hourly_demand.createOrReplaceTempView("hourly_demand")


# 3. Popular routes
popular_routes = spark.sql("""
    SELECT
        pickup_zone,
        dropoff_zone,
        COUNT(*) AS total_trips
    FROM trips
    WHERE pickup_zone IS NOT NULL
      AND dropoff_zone IS NOT NULL
    GROUP BY pickup_zone, dropoff_zone
    ORDER BY total_trips DESC
    LIMIT 10
""")

popular_routes.createOrReplaceTempView("popular_routes")


# 4. Average metrics by borough
borough_metrics = spark.sql("""
    SELECT
        pickup_borough,
        ROUND(AVG(trip_distance), 2) AS avg_distance,
        ROUND(AVG(trip_duration_minutes), 2) AS avg_duration,
        ROUND(AVG(total_amount), 2) AS avg_total_fare,
        COUNT(*) AS total_trips
    FROM trips
    WHERE pickup_borough IS NOT NULL
    GROUP BY pickup_borough
""")

borough_metrics.createOrReplaceTempView("borough_metrics")


# 5. Payment type distribution
payment_analysis = spark.sql("""
    SELECT
        payment_type,
        COUNT(*) AS total_trips,
        ROUND(
            COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
            2
        ) AS percentage
    FROM trips
    GROUP BY payment_type
""")

payment_analysis.createOrReplaceTempView("payment_analysis")


# 6. Zone ranking within each borough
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
    )
    SELECT
        pickup_borough,
        pickup_zone,
        total_trips,
        RANK() OVER (
            PARTITION BY pickup_borough
            ORDER BY total_trips DESC
        ) AS zone_rank
    FROM zone_counts
""")

zone_ranking.createOrReplaceTempView("zone_ranking")


# Function to export each result
def export_result(df, name):

    # CSV
    df.write \
        .mode("overwrite") \
        .option("header", True) \
        .csv(f"../output/csv/{name}")

    # JSON
    df.write \
        .mode("overwrite") \
        .json(f"../output/json/{name}")

    # Parquet
    df.write \
        .mode("overwrite") \
        .parquet(f"../output/parquet/{name}")

    print(name, "exported successfully")


# Export all analytical results
export_result(top_pickup_zones, "top_pickup_zones")
export_result(hourly_demand, "hourly_demand")
export_result(popular_routes, "popular_routes")
export_result(borough_metrics, "borough_metrics")
export_result(payment_analysis, "payment_analysis")
export_result(zone_ranking, "zone_ranking")

print("All analytical results exported successfully!")

spark.stop()
