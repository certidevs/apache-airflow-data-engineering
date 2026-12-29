"""Los 6.273 pedidos enteros por XCom: cuánto ocupa una sola fila."""
import csv
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def xcom_pedidos():
    @task
    def leer_todos() -> list[dict]:
        with DATOS.open(encoding="utf-8") as f:
            return list(csv.DictReader(f))

    @task
    def contar(pedidos: list[dict]):
        print(f"Pedidos recibidos: {len(pedidos)}")

    contar(leer_todos())


xcom_pedidos()
