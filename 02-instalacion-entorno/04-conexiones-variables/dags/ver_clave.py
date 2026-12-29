"""Imprime a propósito las contraseñas de dos conexiones."""
from airflow.sdk import BaseHook, dag, task


@dag(schedule=None, tags=["brujula"])
def ver_clave():
    @task
    def imprimir():
        for conn_id in ["brujula_pruebas", "corta"]:
            clave = BaseHook.get_connection(conn_id).password
            print(f"{conn_id}: {clave}")

    imprimir()


ver_clave()
