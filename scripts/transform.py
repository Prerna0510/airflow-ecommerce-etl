import os
import pandas as pd
from datetime import datetime


def transform_data():
    input_path = f"/opt/airflow/data/raw/products_{datetime.now().date()}.json"
    output_path = f"/opt/airflow/data/raw/products_cleaned_{datetime.now().date()}.parquet"

    if not os.path.exists(input_path):
        raise FileNotFoundError("Raw input file not found")

    df = pd.read_json(input_path)

    # Basic cleaning
    df = df[["id", "title", "price", "category"]]
    df["price"] = df["price"].astype(float)
    df["category"] = df["category"].str.lower().str.strip()

    # Write Parquet (cloud optimized)
    df.to_parquet(output_path, engine="pyarrow", index=False)

    print(f"✅ Parquet file written to {output_path}")
