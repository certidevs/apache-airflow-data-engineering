"""Dos fallos de la API: un 404 que no se repite y un 500 que sí se reintenta."""
from datetime import timedelta

import pendulum

from airflow.providers.http.hooks.http import HttpHook
from airflow.sdk import dag, task
from airflow.sdk.exceptions import AirflowFailException


@task(retries=2, retry_delay=timedelta(seconds=5))
def pedir(endpoint: str) -> int:
    hook = HttpHook(method="GET", http_conn_id="api_productos")
    respuesta = hook.run(endpoint, extra_options={"check_response": False})
    if respuesta.status_code == 404:
        raise AirflowFailException(f"{endpoint} no existe: repetir no lo arregla")
    respuesta.raise_for_status()
    return respuesta.status_code


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def errores_api():
    pedir.override(task_id="pedido_inexistente")("/v1/pedidos/999")
    pedir.override(task_id="api_caida")("/v1/caida")


errores_api()
