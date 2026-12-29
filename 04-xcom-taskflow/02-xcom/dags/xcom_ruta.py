"""Lo grande va al fichero y por XCom solo va la ruta."""
import csv
import json
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")
ARCHIVO = Path("/opt/airflow/trabajo/pedidos.json")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def xcom_ruta():
    @task
    def guardar_ruta() -> str:
        with DATOS.open(encoding="utf-8") as f:
            ARCHIVO.write_text(json.dumps(list(csv.DictReader(f))), encoding="utf-8")
        return str(ARCHIVO)

    @task
    def leer_ruta(ruta: str):
        with open(ruta, encoding="utf-8") as f:
            print(f"Pedidos leídos desde {ruta}: {len(json.load(f))}")

    leer_ruta(guardar_ruta())


xcom_ruta()
