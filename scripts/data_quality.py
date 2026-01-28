import boto3
from datetime import datetime


def run_data_quality_checks():
    s3 = boto3.client("s3")

    bucket_name = "etl-bucket-airflow"  # 👈 MUST MATCH YOUR BUCKET
    prefix = (
        f"ecommerce/products/"
        f"load_date={datetime.now().date()}/"
    )

    response = s3.list_objects_v2(
        Bucket=bucket_name,
        Prefix=prefix
    )

    if "Contents" not in response:
        raise ValueError("❌ Data quality check failed: No files found in S3")

    parquet_files = [
        obj for obj in response["Contents"]
        if obj["Key"].endswith(".parquet")
    ]

    if not parquet_files:
        raise ValueError("❌ Data quality check failed: No Parquet file found")

    file_size = parquet_files[0]["Size"]

    if file_size == 0:
        raise ValueError("❌ Data quality check failed: Parquet file is empty")

    print(
        f"✅ Data quality check passed — "
        f"Parquet file present, size={file_size} bytes"
    )
