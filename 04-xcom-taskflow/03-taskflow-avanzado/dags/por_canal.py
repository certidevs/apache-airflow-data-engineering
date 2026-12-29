"""Un TaskGroup por canal: los tres ficheros de marzo, en paralelo."""
import pendulum
from airflow.sdk import TaskGroup, dag, task
from comunes import contar_fichero

CANALES = {"app": "App", "tienda": "Tienda", "web": "Web"}


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def por_canal():
    @task
    def sumar(resultados: dict[str, int]) -> int:
        print(f"Pedidos de marzo por canal: {resultados}")
        return sum(resultados.values())

    grupos = {}
    for clave, nombre in CANALES.items():
        with TaskGroup(nombre.lower()) as grupo:
            grupos[nombre] = contar_fichero(f"/opt/airflow/datos/canales/{clave}.csv")
    sumar(grupos)


por_canal()
