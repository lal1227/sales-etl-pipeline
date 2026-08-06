"""ETL pipeline for the sales data. Cleans it up and dumps to CSV + sqlite."""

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
    print(f"reading {path}")
    df = pd.read_csv(path)
    print(f"got {len(df)} rows")
    return df


def transform(df):
    print("cleaning data...")

    df = df.drop_duplicates()
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed")

    # fill missing qty/price with median, good enough for this dataset
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())
    df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median())

    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(float)

    df["total_amount"] = (df["quantity"] * df["unit_price"]).round(2)
    df["is_high_value"] = np.where(df["total_amount"] >= HIGH_VALUE_THRESHOLD, True, False)

    region_summary = df.groupby("region")["total_amount"].sum().round(2)
    print("sales by region:")
    print(region_summary)

    df = df.sort_values("order_date").reset_index(drop=True)
    print(f"{len(df)} rows after cleanup")
    return df


def load(df):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_csv(OUTPUT_CSV_PATH, index=False)
    print(f"wrote {OUTPUT_CSV_PATH}")

    conn = sqlite3.connect(OUTPUT_DB_PATH)
    try:
        df.to_sql("sales", conn, if_exists="replace", index=False)
        print(f"loaded into {OUTPUT_DB_PATH} (table: sales)")
    finally:
        conn.close()


def main():
    raw_df = extract(RAW_DATA_PATH)
    clean_df = transform(raw_df)
    load(clean_df)
    print("done.")


if __name__ == "__main__":
    main()
