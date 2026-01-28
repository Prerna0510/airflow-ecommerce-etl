import os
import requests
import json
from datetime import datetime


def extract_data():
    os.makedirs("/opt/airflow/data/raw", exist_ok=True)

    url = "https://fakestoreapi.com/products"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    file_path = f"/opt/airflow/data/raw/products_{datetime.now().date()}.json"
    with open(file_path, "w") as f:
        json.dump(data, f)

    print(f"Saved data to {file_path}")
