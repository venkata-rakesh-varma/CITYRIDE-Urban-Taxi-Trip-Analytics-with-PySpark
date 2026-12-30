# CityRide – Urban Taxi Trip Analytics with PySpark

## Project Overview

CityRide is an urban taxi trip analytics project built using Python,
Apache Spark, PySpark, and Spark SQL.

The project processes NYC yellow taxi trip records and taxi zone
reference data to explore taxi demand, popular routes, trip metrics,
payment patterns, and source data quality.

## Objectives

- Process large taxi trip datasets using Apache Spark.
- Profile and clean raw trip records.
- Enrich trips with pickup and drop-off zone information.
- Analyze taxi demand using Spark SQL.
- Rank pickup zones within each borough.
- Export results in CSV, JSON, and Parquet formats.
- Validate processed and exported datasets.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Apache Spark | Distributed data processing |
| PySpark | Spark integration with Python |
| Spark SQL | Data cleaning and analytics |
| Parquet | Source and processed data storage |
| CSV | Zone lookup and result export |
| JSON | Analytical result export |

## Project Structure

```text
taxi_pyspark/
|
|-- data/
|   |-- raw/
|   |   |-- yellow_tripdata_2026-10.parquet
|   |   |-- taxi_zone_lookup.csv
|   |
|   |-- processed/
|   |   |-- cleaned_trips/
|   |
|   |-- curated/
|       |-- joined_trips/
|       |-- zone_ranking/
|
|-- src/
|   |-- data_ingestion.py
|   |-- data_profiling.py
|   |-- data_cleaning.py
|   |-- data_join.py
|   |-- business_analysis.py
|   |-- advanced_analysis.py
|   |-- export_data.py
|   |-- final_validation.py
|
|-- output/
|   |-- csv/
|   |-- json/
|   |-- parquet/
|
|-- logs/
|-- screenshots/
|-- README.md
|-- CityRide_Project_Documentation.docx
```

## Data Sources

### 1. Yellow Taxi Trip Data

File: `yellow_tripdata_2026-10.parquet`

Contains trip-level information such as:

- Pickup and drop-off timestamps
- Passenger count
- Trip distance
- Pickup and drop-off location IDs
- Payment type
- Fare and additional charges

### 2. Taxi Zone Lookup

File: `taxi_zone_lookup.csv`

Contains:

- LocationID
- Borough
- Zone
- service_zone

Official source:

https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

## Pipeline Workflow

```text
Raw Data
   |
   v
Data Ingestion
   |
   v
Data Profiling
   |
   v
Data Cleaning
   |
   v
Zone Data Joining
   |
   v
Business Analysis
   |
   v
Advanced Analysis
   |
   v
Export Results
   |
   v
Final Validation
```

## Setup Instructions

### 1. Clone or open the project

```bash
cd taxi_pyspark
```

### 2. Install dependencies

```bash
pip install pyspark python-docx
```

### 3. Place input datasets

Ensure these files exist:

```text
data/raw/yellow_tripdata_2026-10.parquet
data/raw/taxi_zone_lookup.csv
```

### 4. Execute the pipeline

Run the scripts from the `src` directory in the following order:

```bash
python data_ingestion.py
python data_profiling.py
python data_cleaning.py
python data_join.py
python business_analysis.py
python advanced_analysis.py
python export_data.py
python final_validation.py
```

Run only after confirming that the preceding stage completed successfully.

## Data Cleaning

The project applies these validation rules:

- Pickup and drop-off timestamps must be present.
- Drop-off time must be later than pickup time.
- Trip distance must be greater than zero.
- Passenger count must be between 1 and 6.
- Fare amount must be greater than zero.
- Pickup and drop-off location IDs must be present.
- Exact duplicate records are removed.

Derived columns include:

- `pickup_date`
- `pickup_hour`
- `pickup_day`
- `trip_duration_minutes`

These are project-specific cleaning rules and should be reviewed against
the source data dictionary before being treated as universal business rules.

## Reported Development Counts

| Metric | Records |
|---|---:|
| Original trip records | 4,366,094 |
| Cleaned trip records | 2,921,021 |
| Excluded records | 1,445,073 |
| Zone lookup records | 265 |

Approximately 33.1% of the original records were excluded by the
combined cleaning process.

These are previously reported development counts, not a guarantee
that a fresh execution will produce identical results.

## Business Questions

1. Which pickup zones generate the highest number of trips?
2. Which hours of the day have the greatest taxi demand?
3. What are the most common pickup-to-drop-off zone pairs?
4. What are average trip distance, duration, and total fare by borough or zone?
5. How do payment types differ across trips?
6. Which zones rank highest within each borough by trip volume?
7. What data-quality issues exist in the source records?

## Output Formats

The export stage is designed to generate:

- CSV datasets
- JSON datasets
- Parquet datasets

Outputs are written under the `output/` directory.

Spark may create a directory containing one or more `part-*` files
rather than a single file. The `_SUCCESS` marker indicates that a
Spark write job completed successfully.

## Validation

The final validation stage checks:

- Raw, cleaned, and joined record counts.
- Duplicate zone lookup IDs.
- Unmatched pickup and drop-off locations.
- Invalid records in the cleaned dataset.
- Ability to reload exported Parquet datasets.

## Findings

Add actual findings after running the analysis scripts.

Examples of the type of finding to document:

- The pickup zones with the highest trip volumes.
- The hours with the greatest taxi demand.
- The most frequently used pickup and drop-off zone pairs.

Do not insert example findings as real results without checking the
actual query output.

## Recommendations

Add recommendations based on the actual analysis results. Potential
areas to investigate include demand-based taxi allocation and
improvements to source data quality.

## Important Notes

- Execute scripts from the `src` directory if they use paths such as
  `../data/raw/...`.
- Confirm the required input files exist before running the pipeline.
- Review cleaning rules and their impact on excluded records.
- Keep actual query outputs and validation results for the final report.
- Spark output paths are generally directories, not individual files.

## Author

**Project:** CityRide – Urban Taxi Trip Analytics with PySpark

**Domain:** Data Engineering and Analytics
