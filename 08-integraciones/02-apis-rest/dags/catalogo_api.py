"""Lee todas las páginas del catálogo desde la API y cuenta sus productos."""
import pendulum

from airflow.providers.http.hooks.http import HttpHook
from airflow.providers.http.operators.http import HttpOperator
from airflow.sdk import dag, task


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def catalogo_api():
    primera = HttpOperator(
        task_id="primera_pagina",
        http_conn_id="api_productos",
        method="GET",
        endpoint="/v1/productos",
        data={"pagina": 1},
        response_filter=lambda respuesta: respuesta.json()["paginas"],
    )

    @task
    def recorrer(paginas):
        hook = HttpHook(method="GET", http_conn_id="api_productos")
        total = 0
        for pagina in range(1, paginas + 1):
            respuesta = hook.run("/v1/productos", data={"pagina": pagina})
            total += len(respuesta.json()["productos"])
        print(f"Productos en {paginas} páginas: {total}")
        return total

    recorrer(primera.output)


catalogo_api()
