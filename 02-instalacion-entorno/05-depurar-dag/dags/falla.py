"""Falla al ejecutarse: el fichero de marzo no está donde cree."""
from pathlib import Path

from airflow.sdk import dag, task

FICHERO = Path("/opt/airflow/datos/canales/marzo.csv")


@dag(schedule=None, tags=["brujula"])
def falla():
    @task
    def leer_marzo():
        return FICHERO.read_text(encoding="utf-8").splitlines()[0]

    leer_marzo()


falla()
