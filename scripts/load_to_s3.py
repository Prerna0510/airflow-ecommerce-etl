import os
import boto3
from datetime import datetime


def load_to_s3():
    file_path = f"/opt/airflow/data/raw/products_cleaned_{datetime.now().date()}.parquet"

    if not os.path.exists(file_path):
        raise FileNotFoundError("Parquet file not found")

    s3 = boto3.client("s3")

    bucket_name = "etl-bucket-airflow"  
    s3_key = (
        f"ecommerce/products/"
        f"load_date={datetime.now().date()}/"
        f"products.parquet"
    )

    s3.upload_file(file_path, bucket_name, s3_key)

    print(f"✅ Uploaded Parquet to s3://{bucket_name}/{s3_key}")
