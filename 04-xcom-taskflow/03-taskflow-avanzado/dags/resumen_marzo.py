"""La misma tarea de comunes.py, en un DAG distinto."""
import pendulum
from airflow.sdk import dag
from comunes import contar_fichero


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def resumen_marzo():
    contar_fichero("/opt/airflow/datos/canales/web.csv")


resumen_marzo()
