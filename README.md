# sales-etl-pipeline

Small ETL script for cleaning up messy sales data with pandas. Started this to practice the kind of cleanup work you actually run into on the job (dupes, missing values, mixed date formats).

## What it does

Reads a raw CSV, cleans/dedupes it, and writes the result to both a clean CSV and a local SQLite db.

## Files

- `data/raw_sales_data.csv` - sample messy data
- `etl_pipeline.py` - the extract/transform/load code
- `requirements.txt` - pandas, numpy

## Running it

```
pip install -r requirements.txt
python etl_pipeline.py
```

No cloud stuff here, just local files. Might extend this later with a real DB target.
