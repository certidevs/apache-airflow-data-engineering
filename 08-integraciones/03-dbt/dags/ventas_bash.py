import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag

from carga_ventas import cargar_ventas

DBT = "/opt/airflow/dbt-venv/bin/dbt"
PROYECTO = "/opt/airflow/dbt"


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
)
def ventas_bash():
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=f"{DBT} build --project-dir {PROYECTO} --profiles-dir {PROYECTO}",
    )
    cargar_ventas() >> dbt_build


ventas_bash()
