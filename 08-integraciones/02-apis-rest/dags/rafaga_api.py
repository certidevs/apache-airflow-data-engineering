"""Cuatro páginas a la vez, con y sin pool, para ver qué hace la API con el exceso."""
import pendulum

from airflow.providers.http.operators.http import HttpOperator
from airflow.sdk import DAG


def rafaga(dag_id, pool=None):
    with DAG(
        dag_id=dag_id,
        schedule=None,
        start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
        catchup=False,
        tags=["brujula"],
    ) as dag:
        for pagina in range(1, 5):
            HttpOperator(
                task_id=f"pagina_{pagina}",
                http_conn_id="api_productos",
                method="GET",
                endpoint="/v1/productos",
                data={"pagina": pagina, "segundos": 8},
                retries=0,
                pool=pool,
            )
    return dag


rafaga_sin_pool = rafaga("rafaga_sin_pool")
rafaga_con_pool = rafaga("rafaga_con_pool", pool="api-productos")
