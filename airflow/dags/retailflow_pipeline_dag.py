from __future__ import annotations

from datetime import datetime

from airflow.operators.bash import BashOperator

from airflow import DAG

with DAG(
    dag_id="retailflow_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["retailflow", "data-engineering"],
) as dag:
    generate_data = BashOperator(
        task_id="generate_raw_data",
        bash_command="python -m retailflow.generate_data",
    )

    run_pipeline = BashOperator(
        task_id="run_bronze_silver_gold_pipeline",
        bash_command="python -m retailflow.run_pipeline",
    )

    generate_data >> run_pipeline
