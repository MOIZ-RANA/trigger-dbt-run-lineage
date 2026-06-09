from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# A simple Python function to simulate a data check
def process_data_summary():
    print("--- Starting Python Processing Data Stage ---")
    data_metrics = {"status": "healthy", "processed_rows": 1250}
    print(f"Metrics Calculation Complete: {data_metrics}")
    print("--- Python Processing Data Stage Finished ---")

with DAG(
        dag_id="mid_level_pipeline",
        start_date=datetime(2024, 1, 1),
        schedule_interval=None,  # Manual trigger only
        catchup=False,
        tags=["learning"],
) as dag:

        # Task 1: A Bash step to simulate setting up folders or checking system space
    step_1_prep = BashOperator(
        task_id="prepare_environment",
        bash_command="echo 'Step 1: Setting up temporary directories and verification files... Done!'"
    )

        # Task 2: A Python step to execute pure Python processing logic
    step_2_python = PythonOperator(
        task_id="run_python_processing",
        python_callable=process_data_summary
    )

        # Task 3: A final Bash step to wrap up the execution
    step_3_cleanup = BashOperator(
        task_id="cleanup_environment",
        bash_command="echo 'Step 3: Cleaning up directories and finalizing DAG status... Done!'"
    )

        # The visual relationship: Step 1 must finish before Step 2 starts, and Step 2 must finish before Step 3 starts.
    step_1_prep >> step_2_python >> step_3_cleanup