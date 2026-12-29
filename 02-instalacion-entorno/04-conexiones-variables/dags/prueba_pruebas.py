"""Consulta con brujula_pruebas: si la contraseña falla, la tarea también."""
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def prueba_pruebas():
    @task
    def contar_ventas():
        hook = PostgresHook(postgres_conn_id="brujula_pruebas")
        return hook.get_records("SELECT count(*) FROM ventas")

    contar_ventas()


prueba_pruebas()
