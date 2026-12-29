"""Informe a las siete: lee el día, haya llegado o no la carga."""
import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(schedule="0 7 * * *",
     start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
     catchup=False, tags=["brujula"])
def informe_hora():
    @task
    def leer_dia(dia: str):
        [(n,)] = PostgresHook(postgres_conn_id="brujula").get_records(
            "SELECT count(*) FROM ventas WHERE dia = %s", parameters=[dia])
        print(f"{dia}: {n} pedidos")

    leer_dia("{{ ds }}")


informe_hora()
