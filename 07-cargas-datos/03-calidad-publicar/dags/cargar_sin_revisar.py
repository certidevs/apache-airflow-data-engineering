"""Carga un día y lo publica sin mirar nada."""
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

import ventas_de_paso


@dag(schedule=None, tags=["brujula"])
def cargar_sin_revisar():
    @task
    def cargar_paso(dia: str):
        hook = PostgresHook(postgres_conn_id="brujula")
        ventas_de_paso.crear_tablas(hook)
        ventas_de_paso.cargar_paso(hook, dia)

    @task
    def publicar(dia: str):
        ventas_de_paso.publicar(PostgresHook(postgres_conn_id="brujula"), dia)

    cargar_paso("{{ ds }}") >> publicar("{{ ds }}")


cargar_sin_revisar()
