☁️ E-commerce ETL Pipeline (Apache Airflow + AWS S3 + Athena)
📌 Project Overview

This project implements an end-to-end cloud ETL pipeline using Apache Airflow for orchestration and AWS S3 + Athena for building a serverless data lake.

The pipeline extracts product data from an external e-commerce API, transforms it using Pandas, stores the data as partitioned Parquet files in S3, and enables SQL-based analytics using Amazon Athena.

The entire workflow is containerized using Docker and designed with production-grade reliability patterns such as retries, SLAs, and idempotent loads.

🏗️ Architecture
FakeStore API
      ↓
Apache Airflow (Docker)
      ↓
Transform (Pandas → Parquet)
      ↓
Amazon S3 (Data Lake, Partitioned)
      ↓
Amazon Athena (Serverless SQL Analytics)

Key Design Choices

Parquet format for efficient columnar storage

Partitioning by load_date for cost-efficient Athena queries

Serverless analytics (no database management)

Modular ETL design for maintainability

🧱 Tech Stack

Apache Airflow 2.x

Python 3.8+

Pandas

Docker & Docker Compose

AWS S3

AWS Athena

boto3

pyarrow

📂 Project Structure
airflow_ecommerce_cloud/
├── dags/
│   └── ecommerce_etl_pipeline.py
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load_to_s3.py
│   └── data_quality.py
├── data/
│   └── raw/
│       └── products_cleaned_YYYY-MM-DD.parquet
├── docker-compose.yaml
└── README.md

🔄 DAG Workflow
extract_data
      ↓
transform_data
      ↓
load_to_s3
      ↓
data_quality_check

⚙️ Pipeline Details
🔹 Extract

Fetches product data from a public REST API

Stores raw data locally for traceability

🔹 Transform

Cleans and normalizes data using Pandas

Converts data into Parquet format

Ensures schema consistency

🔹 Load

Uploads Parquet files to Amazon S3

Data is partitioned by load_date

Idempotent uploads (safe re-runs)

🔹 Query

Athena external table reads directly from S3

Supports SQL analytics without provisioning databases

🗄️ S3 Data Layout
s3://etl-bucket-airflow/
└── ecommerce/
    └── products/
        └── load_date=YYYY-MM-DD/
            └── products.parquet

🧠 Athena Table Definition
CREATE EXTERNAL TABLE IF NOT EXISTS ecommerce.products (
  id INT,
  title STRING,
  price DOUBLE,
  category STRING
)
PARTITIONED BY (load_date DATE)
STORED AS PARQUET
LOCATION 's3://etl-bucket-airflow/ecommerce/products/';

MSCK REPAIR TABLE ecommerce.products;

▶️ How to Run the Project
1️⃣ Start Airflow
docker-compose up -d

2️⃣ Access Airflow UI

URL: http://localhost:8080

Username: admin

Password: admin

3️⃣ Trigger the DAG

Unpause ecommerce_etl_pipeline

Trigger manually or wait for schedule

🔍 Verify Data in Athena
USE ecommerce;

SELECT COUNT(*) FROM products;

SELECT category, COUNT(*)
FROM products
GROUP BY category;

🧪 Data Quality Checks

Ensures dataset is non-empty

Verifies required columns

Designed to fail fast on bad data

🧠 Key Learnings

Designing Airflow DAGs with retries and SLAs

Handling DAG parse-time vs run-time failures

Building a cloud data lake using S3 + Athena

Efficient bulk data handling using Parquet

Managing Athena partitions explicitly

Debugging real-world ETL and orchestration issues

🚀 Future Enhancements

Incremental loading strategy

Automated Athena partition registration

CloudWatch / Slack alerting

CI/CD for DAG validation

Redshift or BigQuery integration

🎤 Interview Summary (One-Liner)

“I built a Dockerized Airflow ETL pipeline that writes partitioned Parquet data to S3 and enables serverless analytics using Athena.”

✅ Project Status

✔ Local ETL pipeline completed
✔ Cloud data lake implemented
✔ Athena queries validated
✔ Production-ready structure

📎 Author

Prerna Gupta
Data Engineering & Analytics Enthusiast