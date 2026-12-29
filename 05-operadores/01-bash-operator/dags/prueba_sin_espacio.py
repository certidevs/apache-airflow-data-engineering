import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["prueba"],
)
def parte_sin_espacio():
    BashOperator(
        task_id="sin_espacio",
        bash_command="/opt/airflow/dags/resumen.sh",
    )


parte_sin_espacio()
