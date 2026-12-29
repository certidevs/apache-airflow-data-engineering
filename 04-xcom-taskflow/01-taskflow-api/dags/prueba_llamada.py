import pendulum
from airflow.sdk import dag, task


@task
def leer() -> int:
    return 42


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def prueba_llamada():
    print(leer())


prueba_llamada()
