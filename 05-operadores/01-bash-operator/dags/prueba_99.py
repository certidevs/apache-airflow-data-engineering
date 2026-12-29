import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["prueba"],
)
def prueba_99():
    BashOperator(task_id="sale_99", bash_command="exit 99")
    BashOperator(task_id="sale_1", bash_command="exit 1")


prueba_99()
