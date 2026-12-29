import csv
from pathlib import Path

from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag, task

ENTRADA = Path("/opt/airflow/trabajo/entrada/web.csv")


@dag(schedule=None, tags=["brujula", "sensores"])
def esperar_fichero():
    esperar = FileSensor(
        task_id="esperar_web",
        filepath=str(ENTRADA),
        fs_conn_id="fs_default",
        poke_interval=10,
        timeout=180,
        mode="reschedule",
    )

    @task
    def contar_filas():
        with ENTRADA.open(encoding="utf-8") as f:
            total = sum(1 for _ in csv.DictReader(f))
        print(f"Filas de Web: {total}")

    esperar >> contar_filas()


esperar_fichero()
