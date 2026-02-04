"""
Example DAG: Kubernetes Pod Operator
Demonstrates running tasks in separate Kubernetes pods.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator


default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    dag_id='kubernetes_example',
    default_args=default_args,
    description='Example using KubernetesPodOperator',
    schedule=None,  # Manual trigger only
    start_date=datetime(2026, 2, 4),
    catchup=False,
    tags=['example', 'kubernetes'],
) as dag:

    # Run a simple Python script in a separate pod
    python_task = KubernetesPodOperator(
        task_id='run_python_in_pod',
        name='python-pod',
        namespace='airflow-ns',
        image='python:3.11-slim',
        cmds=['python', '-c'],
        arguments=['print("Hello from Kubernetes Pod!")'],
        get_logs=True,
        is_delete_operator_pod=True,
    )

    # Run a curl command in alpine
    curl_task = KubernetesPodOperator(
        task_id='curl_example',
        name='curl-pod',
        namespace='airflow-ns',
        image='curlimages/curl:latest',
        cmds=['curl'],
        arguments=['-s', 'https://httpbin.org/get'],
        get_logs=True,
        is_delete_operator_pod=True,
    )

    python_task >> curl_task
