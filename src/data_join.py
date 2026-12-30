
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CityRide Zone Data Joining") \
    .getOrCreate()

# Step 1: Read cleaned trip data
trips_df = spark.read.parquet(
    "../data/processed/cleaned_trips"
)

# Step 2: Read taxi zone lookup data
zones_df = spark.read.csv(
    "../data/raw/taxi_zone_lookup.csv",
    header=True,
    inferSchema=True
)

# Step 3: Create temporary SQL views
trips_df.createOrReplaceTempView("trips")
zones_df.createOrReplaceTempView("zones")

# Step 4: Join pickup and drop-off zones
joined_df = spark.sql("""
    SELECT
        t.*,

        pu.Borough AS pickup_borough,
        pu.Zone AS pickup_zone,

        do.Borough AS dropoff_borough,
        do.Zone AS dropoff_zone

    FROM trips t

    LEFT JOIN zones pu
        ON t.PULocationID = pu.LocationID

    LEFT JOIN zones do
        ON t.DOLocationID = do.LocationID
""")

# Step 5: Create SQL view
joined_df.createOrReplaceTempView("joined_trips")

# Step 6: Display sample records
print("Joined Trip Records:")

spark.sql("""
    SELECT
        PULocationID,
        pickup_borough,
        pickup_zone,
        DOLocationID,
        dropoff_borough,
        dropoff_zone
    FROM joined_trips
    LIMIT 10
""").show(truncate=False)

# Step 7: Check total records
spark.sql("""
    SELECT COUNT(*) AS total_records
    FROM joined_trips
""").show()

# Step 8: Check unmatched pickup locations
spark.sql("""
    SELECT COUNT(*) AS unmatched_pickup
    FROM joined_trips
    WHERE pickup_zone IS NULL
""").show()

# Step 9: Check unmatched drop-off locations
spark.sql("""
    SELECT COUNT(*) AS unmatched_dropoff
    FROM joined_trips
    WHERE dropoff_zone IS NULL
""").show()

# Step 10: Save joined data
joined_df.write \
    .mode("overwrite") \
    .parquet("../data/curated/joined_trips")

print("Zone joining completed successfully!")

spark.stop()
