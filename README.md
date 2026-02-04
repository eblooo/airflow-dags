# Airflow DAGs Repository

This repository contains DAGs for Apache Airflow.

## Structure

```
dags/
├── hello_world.py        # Simple example DAG
└── kubernetes_example.py # KubernetesPodOperator example
```

## DAGs

### hello_world
- **Schedule**: Daily (`@daily`)
- **Description**: Simple Hello World DAG demonstrating basic operators
- **Tasks**: say_hello → print_date → bash_echo

### kubernetes_example  
- **Schedule**: Manual trigger only
- **Description**: Demonstrates running tasks in separate Kubernetes pods
- **Tasks**: run_python_in_pod → curl_example

## Adding New DAGs

1. Create a new `.py` file in the `dags/` folder
2. Define your DAG using the Airflow DAG context manager
3. Commit and push to `main` branch
4. Airflow will automatically sync (within 60 seconds)

## Example DAG Template

```python
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

with DAG(
    dag_id='my_dag',
    start_date=datetime(2026, 2, 4),
    schedule='@daily',
    catchup=False,
) as dag:
    
    task = PythonOperator(
        task_id='my_task',
        python_callable=lambda: print("Hello!"),
    )
```
