"""Una tarea que devuelve un objeto propio: Airflow no puede guardarlo."""
import pendulum
from airflow.sdk import dag, task


class Parte:
    def __init__(self, total: str):
        self.total = total


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def fallo_objeto():
    @task
    def hacer() -> Parte:
        return Parte("801.76")

    @task
    def mostrar(parte: Parte):
        print(parte.total)

    mostrar(hacer())


fallo_objeto()
