
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide Business Analysis") \
    .getOrCreate()

# Read joined taxi data
trips_df = spark.read.parquet(
    "../data/curated/joined_trips"
)

# Create temporary SQL view
trips_df.createOrReplaceTempView("trips")


# 1. Total trips by pickup borough
print("Trips by Pickup Borough")

spark.sql("""
    SELECT
        pickup_borough,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_borough
    ORDER BY total_trips DESC
""").show()


# 2. Trips by pickup hour
print("Trips by Pickup Hour")

spark.sql("""
    SELECT
        pickup_hour,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_hour
    ORDER BY pickup_hour
""").show()


# 3. Most popular pickup and drop-off routes
print("Top 10 Popular Routes")

spark.sql("""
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
""").show(truncate=False)


# 4. Average trip distance and duration by borough
print("Average Trip Metrics by Borough")

spark.sql("""
    SELECT
        pickup_borough,
        ROUND(AVG(trip_distance), 2) AS avg_distance,
        ROUND(AVG(trip_duration_minutes), 2) AS avg_duration,
        ROUND(AVG(total_amount), 2) AS avg_total_amount
    FROM trips
    WHERE pickup_borough IS NOT NULL
    GROUP BY pickup_borough
    ORDER BY avg_total_amount DESC
""").show()


# 5. Payment type distribution
print("Payment Type Distribution")

spark.sql("""
    SELECT
        payment_type,
        COUNT(*) AS total_trips,
        ROUND(
            COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
            2
        ) AS percentage
    FROM trips
    GROUP BY payment_type
    ORDER BY total_trips DESC
""").show()


# 6. Daily trip demand
print("Daily Trip Demand")

spark.sql("""
    SELECT
        pickup_date,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_date
    ORDER BY pickup_date
""").show(31)


# Save borough analysis
borough_analysis = spark.sql("""
    SELECT
        pickup_borough,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_borough
""")

borough_analysis.write.mode("overwrite").parquet(
    "../data/curated/borough_analysis"
)
# QUESTION 1: Top pickup zones
print("1. TOP PICKUP ZONES")

spark.sql("""
    SELECT
        pickup_borough,
        pickup_zone,
        COUNT(*) AS total_trips
    FROM trips
    WHERE pickup_zone IS NOT NULL
    GROUP BY pickup_borough, pickup_zone
    ORDER BY total_trips DESC
    LIMIT 10
""").show(truncate=False)


# QUESTION 2: Taxi demand by hour
print("2. TAXI DEMAND BY HOUR")

spark.sql("""
    SELECT
        pickup_hour,
        COUNT(*) AS total_trips
    FROM trips
    GROUP BY pickup_hour
    ORDER BY total_trips DESC
""").show()


# QUESTION 3: Most common routes
print("3. TOP PICKUP AND DROPOFF ROUTES")

spark.sql("""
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
""").show(truncate=False)


# QUESTION 4A: Average metrics by borough
print("4A. AVERAGE METRICS BY BOROUGH")

spark.sql("""
    SELECT
        pickup_borough,
        ROUND(AVG(trip_distance), 2) AS avg_distance,
        ROUND(AVG(trip_duration_minutes), 2) AS avg_duration,
        ROUND(AVG(total_amount), 2) AS avg_total_fare
    FROM trips
    WHERE pickup_borough IS NOT NULL
    GROUP BY pickup_borough
    ORDER BY avg_total_fare DESC
""").show(truncate=False)


# QUESTION 4B: Average metrics by pickup zone
print("4B. AVERAGE METRICS BY PICKUP ZONE")

spark.sql("""
    SELECT
        pickup_zone,
        ROUND(AVG(trip_distance), 2) AS avg_distance,
        ROUND(AVG(trip_duration_minutes), 2) AS avg_duration,
        ROUND(AVG(total_amount), 2) AS avg_total_fare,
        COUNT(*) AS total_trips
    FROM trips
    WHERE pickup_zone IS NOT NULL
    GROUP BY pickup_zone
    ORDER BY total_trips DESC
    LIMIT 10
""").show(truncate=False)


# QUESTION 5: Payment type distribution
print("5. PAYMENT TYPE DISTRIBUTION")

spark.sql("""
    SELECT
        payment_type,
        COUNT(*) AS total_trips,
        ROUND(
            COUNT(*) * 100.0 /
            SUM(COUNT(*)) OVER (),
            2
        ) AS percentage
    FROM trips
    GROUP BY payment_type
    ORDER BY total_trips DESC
""").show()


print("Business analysis completed successfully!")

spark.stop()
