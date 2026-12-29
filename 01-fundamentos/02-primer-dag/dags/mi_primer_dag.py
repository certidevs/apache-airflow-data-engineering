import csv
from collections import Counter
from pathlib import Path

from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")
DIA = "2025-03-10"


@dag(schedule=None, tags=["brujula"])
def mi_primer_dag():
    @task
    def leer_pedidos_del_dia():
        with DATOS.open(encoding="utf-8", newline="") as fichero:
            return [p for p in csv.DictReader(fichero) if p["fecha"].startswith(DIA)]

    @task
    def contar_por_canal(pedidos):
        conteo = Counter(p["canal"] for p in pedidos)
        for canal, total in sorted(conteo.items()):
            print(f"{canal}: {total}")
        print(f"Pedidos: {len(pedidos)}")

    contar_por_canal(leer_pedidos_del_dia())


mi_primer_dag()
