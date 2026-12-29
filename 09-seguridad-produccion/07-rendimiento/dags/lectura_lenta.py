import pandas as pd
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

# Fuera de las tareas: se ejecuta cada vez que Airflow lee el fichero
PostgresHook("brujula").get_first("SELECT pg_sleep(2)")


@dag(schedule=None, tags=["brujula"])
def lectura_lenta():
    @task
    def contar():
        print(len(pd.DataFrame()))

    contar()


lectura_lenta()
