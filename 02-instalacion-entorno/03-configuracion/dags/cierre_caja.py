"""Cierra la caja cada día a las 6."""
from datetime import datetime

from airflow.sdk import dag, task


@dag(schedule="0 6 * * *", start_date=datetime(2025, 3, 1))
def cierre_caja():
    @task
    def cerrar():
        print("caja cerrada")

    cerrar()


cierre_caja()
