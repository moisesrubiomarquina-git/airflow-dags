from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# DAG definition
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='example_kubernetes_executor',
    default_args=default_args,
    description='Run tasks using KubernetesExecutor with custom pod config',
    schedule_interval=None,
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['example'],
) as dag:

    # Task with custom Kubernetes pod configuration
    t1 = BashOperator(
        task_id='run_echo',
        bash_command='echo "Hello from KubernetesExecutor!"',
        executor_config={
            "KubernetesExecutor": {
                "image": "apache/airflow:2.6.3",
                "labels": {"foo": "bar"},
                "annotations": {"key": "value"},
                "resources": {
                    "request_memory": "512Mi",
                    "request_cpu": "250m",
                    "limit_memory": "1Gi",
                    "limit_cpu": "500m"
                },
            }
        },
    )
