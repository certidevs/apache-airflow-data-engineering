import pendulum
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.sdk import dag


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["prueba"],
)
def prueba_conn():
    SQLExecuteQueryOperator(
        task_id="mal_escrita",
        sql="SELECT 1;",
        conn_id="brujulaa",
    )


prueba_conn()
