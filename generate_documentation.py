
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_NAME = "CityRide – Urban Taxi Trip Analytics with PySpark"

BASE_DIR = Path(__file__).resolve().parent

DOCX_PATH = BASE_DIR / "CityRide_Project_Documentation.docx"
README_PATH = BASE_DIR / "README.md"


# --------------------------------------------------
# DOCUMENTATION CONTENT
# --------------------------------------------------

def add_heading(doc, text, level=1):
    doc.add_heading(text, level=level)


def add_paragraph(doc, text):
    doc.add_paragraph(text)


def add_bullet(doc, text):
    doc.add_paragraph(text, style="List Bullet")


def create_documentation():

    doc = Document()

    # Page configuration
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    # Default font
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)

    # Title
    title = doc.add_heading(PROJECT_NAME, 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_paragraph(
        "Project Documentation | Data Engineering and Analytics"
    )
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    # 1. Introduction
    add_heading(doc, "1. Introduction")

    add_paragraph(
        doc,
        "CityRide is an urban taxi trip analytics project developed using "
        "Apache Spark and PySpark. The project processes NYC yellow taxi "
        "trip records and taxi zone reference data to identify travel "
        "patterns, demand trends, popular routes, and data-quality issues."
    )

    add_paragraph(
        doc,
        "The project demonstrates a data engineering workflow covering "
        "data ingestion, profiling, cleaning, transformation, joining, "
        "business analysis, and output generation."
    )

    # 2. Objectives
    add_heading(doc, "2. Project Objectives")

    objectives = [
        "Load large taxi trip datasets using Apache Spark.",
        "Profile the source data to identify quality issues.",
        "Clean invalid and incomplete trip records.",
        "Enrich trip records with pickup and drop-off zone information.",
        "Use Spark SQL to answer business questions.",
        "Apply SQL window functions for zone ranking.",
        "Export analytical results in CSV, JSON, and Parquet formats.",
        "Validate the final datasets."
    ]

    for item in objectives:
        add_bullet(doc, item)

    # 3. Data Sources
    add_heading(doc, "3. Data Sources")

    add_paragraph(
        doc,
        "The project uses the following datasets:"
    )

    add_bullet(
        doc,
        "Yellow Taxi Trip Data: yellow_tripdata_2026-10.parquet"
    )

    add_bullet(
        doc,
        "Taxi Zone Lookup: taxi_zone_lookup.csv"
    )

    add_paragraph(
        doc,
        "The trip dataset contains trip timestamps, passenger counts, "
        "trip distances, location IDs, payment types, and fare-related "
        "columns. The zone lookup dataset maps location IDs to boroughs "
        "and taxi zone names."
    )

    add_paragraph(
        doc,
        "Official data source: "
        "https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page"
    )

    # 4. Technology Stack
    add_heading(doc, "4. Technology Stack")

    technologies = [
        "Python",
        "Apache Spark",
        "PySpark",
        "Spark SQL",
        "Parquet",
        "CSV",
        "JSON",
        "Microsoft Windows"
    ]

    for item in technologies:
        add_bullet(doc, item)

    add_paragraph(
        doc,
        "Spark SQL is used for data profiling, cleaning, joins, "
        "aggregations, and analytical queries. PySpark DataFrame reader "
        "and writer APIs are used for file input and output."
    )

    # 5. Project Architecture
    add_heading(doc, "5. Project Structure")

    structure = """taxi_pyspark/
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
|-- generate_documentation.py
|-- CityRide_Project_Documentation.docx
|-- README.md
"""

    doc.add_paragraph(structure)

    # 6. Data Ingestion
    add_heading(doc, "6. Data Ingestion")

    add_paragraph(
        doc,
        "The ingestion stage reads the raw Parquet trip dataset and "
        "the taxi zone lookup CSV file into Spark DataFrames."
    )

    add_paragraph(
        doc,
        "Reported source record counts during development:"
    )

    add_bullet(doc, "Taxi trip records: 4,366,094")
    add_bullet(doc, "Taxi zone lookup records: 265")

    # 7. Data Profiling
    add_heading(doc, "7. Data Profiling")

    add_paragraph(
        doc,
        "Data profiling is performed to understand the source dataset "
        "before cleaning. The checks include:"
    )

    profiling_checks = [
        "Total record count.",
        "Null values in important columns.",
        "Duplicate records.",
        "Invalid trip distances.",
        "Invalid passenger counts.",
        "Invalid fare amounts.",
        "Invalid pickup and drop-off timestamps.",
        "Missing pickup and drop-off location IDs."
    ]

    for item in profiling_checks:
        add_bullet(doc, item)

    # 8. Data Cleaning
    add_heading(doc, "8. Data Cleaning and Transformation")

    add_paragraph(
        doc,
        "Spark SQL is used to remove exact duplicate records and filter "
        "records that do not satisfy the project's validation rules."
    )

    add_paragraph(doc, "The applied validation rules include:")

    cleaning_rules = [
        "Pickup and drop-off timestamps must not be NULL.",
        "Drop-off time must be later than pickup time.",
        "Trip distance must be greater than zero.",
        "Passenger count must be between 1 and 6.",
        "Fare amount must be greater than zero.",
        "Pickup and drop-off location IDs must not be NULL."
    ]

    for item in cleaning_rules:
        add_bullet(doc, item)

    add_paragraph(
        doc,
        "The cleaning stage also derives pickup date, pickup hour, "
        "day of week, and trip duration in minutes."
    )

    add_paragraph(doc, "Reported cleaning results:")

    add_bullet(doc, "Original records: 4,366,094")
    add_bullet(doc, "Cleaned records: 2,921,021")
    add_bullet(doc, "Excluded records: 1,445,073")
    add_bullet(doc, "Approximately 33.1% of source records were excluded.")

    add_paragraph(
        doc,
        "These counts are development results and should be revalidated "
        "when the pipeline is executed again. The validation rules are "
        "project-specific assumptions and should be reviewed against "
        "the source data dictionary. Individual rejection counts should "
        "be calculated separately if a per-rule breakdown is required."
    )

    # 9. Data Joining
    add_heading(doc, "9. Data Joining")

    add_paragraph(
        doc,
        "The cleaned trip dataset is joined with the taxi zone lookup "
        "dataset using Spark SQL LEFT JOIN operations."
    )

    add_bullet(
        doc,
        "Pickup Location ID is matched with the zone lookup LocationID."
    )

    add_bullet(
        doc,
        "Drop-off Location ID is matched with the zone lookup LocationID."
    )

    add_paragraph(
        doc,
        "The resulting dataset contains pickup borough, pickup zone, "
        "drop-off borough, and drop-off zone information. LEFT JOIN "
        "preserves trip records even when a zone lookup is unavailable."
    )

    # 10. Business Analysis
    add_heading(doc, "10. Business Analysis")

    questions = [
        "Which pickup zones generate the highest number of trips?",
        "Which hours of the day have the greatest taxi demand?",
        "What are the most common pickup-to-drop-off zone pairs?",
        "What are average trip distance, duration, and total fare by borough or zone?",
        "How do payment types differ across trips?",
        "Which zones rank highest within each borough by trip volume?",
        "What data-quality issues exist in the source records?"
    ]

    for i, question in enumerate(questions, 1):
        add_paragraph(doc, f"Q{i}. {question}")

    add_paragraph(
        doc,
        "Spark SQL GROUP BY, aggregate functions, CASE expressions, "
        "and window functions are used to answer these questions. "
        "Actual query outputs should be inserted into the final report "
        "after the analysis scripts have been executed."
    )

    # 11. Advanced Analysis
    add_heading(doc, "11. Advanced Analysis")

    add_paragraph(
        doc,
        "The project uses SQL window functions, including RANK(), "
        "with PARTITION BY borough to rank pickup zones based on "
        "their trip volume within each borough."
    )

    add_paragraph(
        doc,
        "The analysis also checks invalid source records and unmatched "
        "pickup or drop-off location IDs."
    )

    # 12. Export
    add_heading(doc, "12. Exporting Results")

    add_paragraph(
        doc,
        "Analytical outputs are designed to be exported in three formats:"
    )

    add_bullet(doc, "CSV – for spreadsheet-based analysis.")
    add_bullet(doc, "JSON – for structured data exchange.")
    add_bullet(doc, "Parquet – for efficient analytical storage.")

    add_paragraph(
        doc,
        "Spark writes datasets as output directories containing part "
        "files. A successful write commonly creates an _SUCCESS marker."
    )

    # 13. Validation
    add_heading(doc, "13. Final Validation")

    validation = [
        "Compare raw, cleaned, and joined record counts.",
        "Check for duplicate zone lookup IDs.",
        "Check for unmatched pickup and drop-off zones.",
        "Verify that cleaned records satisfy the validation rules.",
        "Reload exported Parquet outputs to confirm readability."
    ]

    for item in validation:
        add_bullet(doc, item)

    # 14. Findings
    add_heading(doc, "14. Findings and Recommendations")

    add_paragraph(
        doc,
        "The following findings should be completed after executing "
        "the business analysis scripts:"
    )

    for i in range(1, 4):
        add_paragraph(
            doc,
            f"Finding {i}: [Insert a finding supported by the actual query output.]"
        )

    add_paragraph(doc, "Recommendations:")

    add_bullet(
        doc,
        "[Insert a recommendation supported by the observed taxi demand patterns.]"
    )

    add_bullet(
        doc,
        "[Insert a recommendation based on the data-quality analysis.]"
    )

    # 15. Conclusion
    add_heading(doc, "15. Conclusion")

    add_paragraph(
        doc,
        "CityRide demonstrates an end-to-end taxi trip data processing "
        "and analytics workflow using Apache Spark and Spark SQL. "
        "The project covers ingestion, profiling, cleaning, enrichment, "
        "business analysis, and validation. Once all analytical scripts "
        "are executed and their actual results are added, the project "
        "can provide useful insights into urban taxi demand and travel "
        "patterns."
    )

    # Save document
    doc.save(DOCX_PATH)

    print(f"Documentation created: {DOCX_PATH}")


# --------------------------------------------------
# README CONTENT
# --------------------------------------------------

def create_readme():

    readme = r"""# CityRide – Urban Taxi Trip Analytics with PySpark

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
"""

    README_PATH.write_text(readme, encoding="utf-8")

    print(f"README created: {README_PATH}")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    create_documentation()
    create_readme()

    print("\nBoth project documentation files generated successfully!")
