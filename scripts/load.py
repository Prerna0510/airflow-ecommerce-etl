import os
import pandas as pd
import psycopg2
from datetime import datetime
from psycopg2.extras import execute_values


def load_data():
    file_path = f"/opt/airflow/data/raw/products_cleaned_{datetime.now().date()}.csv"

    if not os.path.exists(file_path):
        raise FileNotFoundError("Transformed file not found")

    df = pd.read_csv(file_path)

    # Add audit column
    df["load_date"] = datetime.now().date()

    conn = psycopg2.connect(
        host="postgres",
        dbname="ecommerce",
        user="airflow",
        password="airflow"
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT PRIMARY KEY,
            title TEXT,
            price NUMERIC,
            category TEXT,
            load_date DATE
        )
    """)

    # ✅ Convert pandas / numpy types to native Python types
    records = list(
        df[["id", "title", "price", "category", "load_date"]]
        .itertuples(index=False, name=None)
    )

    execute_values(
        cur,
        """
        INSERT INTO products (id, title, price, category, load_date)
        VALUES %s
        ON CONFLICT (id) DO NOTHING
        """,
        records
    )

    conn.commit()
    cur.close()
    conn.close()

    print("✅ Data successfully loaded into Postgres")
