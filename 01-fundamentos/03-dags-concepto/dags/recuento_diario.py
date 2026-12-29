import csv
from pathlib import Path

from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")
DIA = "2025-03-10"


@dag(schedule=None, tags=["brujula"])
def recuento_diario():
    @task
    def comprobar_fichero():
        if not DATOS.exists():
            raise FileNotFoundError(f"No ha llegado {DATOS.name}")

    @task
    def contar_pedidos():
        with DATOS.open(encoding="utf-8", newline="") as fichero:
            total = sum(p["fecha"].startswith(DIA) for p in csv.DictReader(fichero))
        print(f"Pedidos: {total}")

    comprobar_fichero() >> contar_pedidos()


recuento_diario()
