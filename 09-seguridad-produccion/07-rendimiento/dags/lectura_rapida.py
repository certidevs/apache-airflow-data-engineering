from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def lectura_rapida():
    @task
    def contar():
        import pandas as pd

        PostgresHook("brujula").get_first("SELECT pg_sleep(2)")
        print(len(pd.DataFrame()))

    contar()


lectura_rapida()
