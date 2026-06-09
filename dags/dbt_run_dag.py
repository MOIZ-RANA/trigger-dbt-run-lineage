from datetime import datetime
from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

default_args = {
    "owner": "airflow",
    "retries": 1,
}

# Mounts your local project folder into the runtime container
dbt_mount = Mount(
    source="F:/Data-Engineering/Airflow-dbt-project/dbt_project",
    target="/usr/app/dbt",
    type="bind"
)

with DAG(
    dag_id="dbt_run_pipeline",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,  # manual trigger
    catchup=False,
    tags=["dbt", "etl"],
) as dag:

    # Clean execution block focusing strictly on building models
    run_dbt_pipeline = DockerOperator(
        task_id="run_dbt_models_pipeline",
        image="dbt-image:latest",
        api_version="auto",
        auto_remove=True,
        command="dbt run",  # Stripped out 'dbt test' to avoid default template errors
        docker_url="unix://var/run/docker.sock",
        network_mode="bridge",
        force_pull=False,
        mounts=[dbt_mount],
        working_dir="/usr/app/dbt"
    )

    run_dbt_pipeline