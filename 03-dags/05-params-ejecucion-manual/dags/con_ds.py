from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

with DAG("con_ds", schedule=None, tags=["brujula", "params"]):
    BashOperator(task_id="parte", bash_command='echo "Parte del día {{ ds }}"')
