import csv
from pathlib import Path

from airflow.sdk import dag, task

ENTRADA = Path("/opt/airflow/trabajo/entrada/pedidos.csv")


@dag(schedule=None, tags=["brujula", "sensores"])
def hay_pedidos():
    @task.sensor(poke_interval=10, timeout=120, mode="reschedule")
    def esperar_dia():
        if not ENTRADA.exists():
            return False
        with ENTRADA.open(encoding="utf-8") as f:
            total = sum(p["fecha"].startswith("2025-03-10") for p in csv.DictReader(f))
        print(f"Pedidos del 10 de marzo: {total}")
        return total > 0

    @task
    def avisar():
        print("El día ya está en el fichero")

    esperar_dia() >> avisar()


hay_pedidos()
