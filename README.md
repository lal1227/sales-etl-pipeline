# Sales ETL Pipeline

A small, self-contained ETL (Extract, Transform, Load) pipeline built in Python. It reads raw daily sales data, cleans and enriches it with Pandas and NumPy, and loads the processed result into a local SQLite database and a clean CSV file. Built as a lightweight demo of core data engineering skills: extraction, data quality handling, transformation logic, and loading into a queryable store.

## Tech Stack

Python 3, Pandas, NumPy, and SQLite3 (standard library).

## Project Structure

```
sales-etl-pipeline/
├── data/
│   └── raw_sales_data.csv     (Sample raw input data, messy, real-world style)
├── output/                    (Generated after running the pipeline)
│   ├── clean_sales_data.csv
│   └── sales.db
├── etl_pipeline.py            (Main ETL script)
├── requirements.txt
└── README.md
```

## What the Pipeline Does

### Extract
Reads raw sales records from data/raw_sales_data.csv, including common real-world issues like missing values, duplicate rows, and inconsistent date formats.

### Transform
Using Pandas and NumPy, the pipeline handles the following. It removes exact duplicate records. It standardizes date formats. It fills missing quantity and price values using column-level medians. It calculates a total_amount column as quantity multiplied by unit price. It flags high-value orders above a configurable threshold. It also adds summary statistics per region.

### Load
The pipeline writes the cleaned dataset to output/clean_sales_data.csv for easy inspection, and to output/sales.db, a local SQLite database with a sales table so the data can be queried with SQL.

## How to Run

First, install dependencies with the command below.

```
pip install -r requirements.txt
```

Then run the pipeline.

```
python etl_pipeline.py
```

Finally, check the output folder for the cleaned CSV and SQLite database.

## Why This Project

This project reflects the kind of ETL work I do day to day as a Data Engineer: pulling in imperfect source data, applying validation and transformation rules, and loading it somewhere queryable for downstream reporting or analytics. It's intentionally kept small and dependency-light so it's easy to read end-to-end, while mirroring the same extract-transform-load pattern used in larger pipelines built with tools like Spark, Kafka, and Snowflake.
