import sys
from datetime import datetime

# Make scripts folder importable
SCRIPTS_PATH = "/opt/airflow/scripts"
if SCRIPTS_PATH not in sys.path:
    sys.path.append(SCRIPTS_PATH)

from extract import extract_data
from transform import transform_data
from load_to_s3 import load_to_s3
from data_quality import run_data_quality_checks


from airflow import DAG
from airflow.operators.python import PythonOperator


from datetime import timedelta

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
    "email_on_failure": False,
    "email_on_retry": False,
}


with DAG(
    dag_id="ecommerce_etl_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 20),
    schedule_interval="@daily",
    catchup=False,
    tags=["etl", "ecommerce"],
) as dag:

    extract_task = PythonOperator(
    task_id="extract_data",
    python_callable=extract_data,
    sla=timedelta(minutes=5),
    )


    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data,
        sla=timedelta(minutes=5),
    )

    load_task = PythonOperator(
    task_id="load_to_s3",
    python_callable=load_to_s3,
    )
    quality_check_task = PythonOperator(
    task_id="data_quality_check",
    python_callable=run_data_quality_checks,
    )


    extract_task >> transform_task >> load_task >> quality_check_task
