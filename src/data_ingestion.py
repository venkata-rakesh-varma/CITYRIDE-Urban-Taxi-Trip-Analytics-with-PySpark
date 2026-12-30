
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, when

spark = SparkSession.builder \
    .appName("Data Ingestion") \
    .getOrCreate()

trip_path = "../data/raw/yellow_tripdata_2026-10.parquet"
zone_path = "../data/raw/taxi_zone_lookup.csv"

# Read Parquet dataset
trips_df = spark.read.parquet(trip_path)

# Read CSV dataset
zones_df = spark.read.csv(
    zone_path,
    header=True,
    inferSchema=True
)

# Display records
trips_df.show(5)
zones_df.show(5)

# Display schemas
trips_df.printSchema()
zones_df.printSchema()

# Display record counts
print("Total Trips:", trips_df.count())
print("Total Zones:", zones_df.count())

spark.stop()
