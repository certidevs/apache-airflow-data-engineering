import csv
from pathlib import Path

from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag, task

ENTRADA = Path("/opt/airflow/trabajo/entrada/pedidos.csv")


@dag(schedule=None, tags=["brujula", "sensores"])
def esperando_fichero():
    esperar = FileSensor(
        task_id="esperar_pedidos",
        filepath=str(ENTRADA),
        fs_conn_id="fs_default",
        poke_interval=10,
        timeout=180,
        mode="reschedule",
    )

    @task
    def contar_pedidos():
        with ENTRADA.open(encoding="utf-8") as f:
            total = sum(1 for _ in csv.DictReader(f))
        print(f"Pedidos en el fichero: {total}")

    esperar >> contar_pedidos()


esperando_fichero()
