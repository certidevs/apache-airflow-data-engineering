"""El mismo trabajo, pero la carga falla: la limpieza corre igualmente."""
import csv
from pathlib import Path

import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, setup, task, teardown

DATOS = Path("/opt/airflow/datos")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def limpieza_rompe():
    @setup
    def crear_tabla():
        PostgresHook(postgres_conn_id="brujula").run(
            "CREATE TABLE IF NOT EXISTS parte_temporal (pedido_id text, dia text)"
        )

    @task
    def cargar_dia():
        with (DATOS / "rotos" / "tienda.csv").open(encoding="utf-8") as f:
            primera = next(csv.DictReader(f))
        if "pedido_id" not in primera:
            raise ValueError("Fichero roto: falta la columna pedido_id")

    @teardown
    def borrar_tabla():
        PostgresHook(postgres_conn_id="brujula").run("DROP TABLE IF EXISTS parte_temporal")

    crear_tabla() >> cargar_dia() >> borrar_tabla()


limpieza_rompe()
