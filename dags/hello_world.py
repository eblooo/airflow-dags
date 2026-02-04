"""
Example DAG: Hello World
This is a simple example DAG to demonstrate Airflow functionality.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


def print_hello():
    print("Hello from Airflow!")
    return "Hello task completed"


def print_date(**context):
    execution_date = context['ds']
    print(f"Execution date: {execution_date}")
    return execution_date


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='hello_world',
    default_args=default_args,
    description='A simple Hello World DAG',
    schedule='@daily',
    start_date=datetime(2026, 2, 4),
    catchup=False,
    tags=['example', 'hello'],
) as dag:

    hello_task = PythonOperator(
        task_id='say_hello',
        python_callable=print_hello,
    )

    date_task = PythonOperator(
        task_id='print_date',
        python_callable=print_date,
    )

    bash_task = BashOperator(
        task_id='bash_echo',
        bash_command='echo "Workflow completed at $(date)"',
    )

    # Define task dependencies
    hello_task >> date_task >> bash_task
