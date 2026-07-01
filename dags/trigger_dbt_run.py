from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='dbt_snowflake_pipeline',
    default_args=default_args,
    description='A clean DAG to trigger dbt snowflake runs',
    schedule_interval=None,
    catchup=False,
) as dag:

    # Points both arguments safely to the shared mounted directory
    run_dbt = BashOperator(
        task_id='run_dbt_models',
        bash_command='dbt run --project-dir /opt/airflow/dbt_project --profiles-dir /opt/airflow/dbt_project',
    )

    run_dbt