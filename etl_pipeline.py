"""
Sales ETL Pipeline
-------------------
A small ETL (Extract, Transform, Load) pipeline that reads raw sales data,
cleans and enriches it with pandas and numpy, and loads the result into a
clean CSV file and a local SQLite database.
"""

import os
import sqlite3

import numpy as np
import pandas as pd

RAW_DATA_PATH = os.path.join("data", "raw_sales_data.csv")
OUTPUT_DIR = "output"
OUTPUT_CSV_PATH = os.path.join(OUTPUT_DIR, "clean_sales_data.csv")
OUTPUT_DB_PATH = os.path.join(OUTPUT_DIR, "sales.db")
HIGH_VALUE_THRESHOLD = 300.0


def extract(path):
    """Read the raw sales CSV file into a DataFrame."""
    print(f"Extracting raw data from {path}")
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} raw rows")
    return df


def transform(df):
    """Clean, standardize, and enrich the raw sales data."""
    print("Transforming data...")

    df = df.drop_duplicates()

    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed")

    df["quantity"] = df["quantity"].fillna(df["quantity"].median())
    df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median())

    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(float)

    df["total_amount"] = (df["quantity"] * df["unit_price"]).round(2)

    df["is_high_value"] = np.where(df["total_amount"] >= HIGH_VALUE_THRESHOLD, True, False)

    region_summary = df.groupby("region")["total_amount"].sum().round(2)
    print("Total sales by region:")
    print(region_summary)

    df = df.sort_values("order_date").reset_index(drop=True)

    print(f"Transformed dataset has {len(df)} rows after removing duplicates")
    return df


def load(df):
    """Write the cleaned data to a CSV file and a SQLite database."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_csv(OUTPUT_CSV_PATH, index=False)
    print(f"Wrote cleaned data to {OUTPUT_CSV_PATH}")

    conn = sqlite3.connect(OUTPUT_DB_PATH)
    try:
        df.to_sql("sales", conn, if_exists="replace", index=False)
        print(f"Loaded data into {OUTPUT_DB_PATH} (table: sales)")
    finally:
        conn.close()


def main():
    raw_df = extract(RAW_DATA_PATH)
    clean_df = transform(raw_df)
    load(clean_df)
    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    main()
