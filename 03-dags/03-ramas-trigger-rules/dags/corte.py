from pathlib import Path

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "ramas"])
def corte():
    @task.short_circuit
    def hay_fichero() -> bool:
        return Path("/opt/airflow/datos/canales/telefono.csv").exists()

    @task
    def cargar():
        print("cargando")

    @task(trigger_rule="all_done")
    def registrar():
        print("registro")

    hay_fichero() >> cargar() >> registrar()


corte()
