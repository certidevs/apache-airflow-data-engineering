"""Una tabla temporal que se crea y se borra aunque el trabajo falle."""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, setup, task, teardown

DATOS = Path("/opt/airflow/datos")
DIA = "2025-03-10"


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def limpieza():
    @setup
    def crear_tabla():
        PostgresHook(postgres_conn_id="brujula").run(
            "CREATE TABLE IF NOT EXISTS parte_temporal ("
            "pedido_id text, dia text, canal text, estado text,"
            " importe numeric(10, 2))"
        )

    @task
    def cargar_dia():
        pedidos = {
            p["pedido_id"]: p
            for p in csv.DictReader((DATOS / "pedidos.csv").open(encoding="utf-8"))
            if p["fecha"].startswith(DIA)
        }
        hook = PostgresHook(postgres_conn_id="brujula")
        lineas = []
        for linea in csv.DictReader((DATOS / "lineas_pedido.csv").open(encoding="utf-8")):
            if linea["pedido_id"] in pedidos:
                pedido = pedidos[linea["pedido_id"]]
                importe = (
                    Decimal(linea["unidades"])
                    * Decimal(linea["precio"])
                    * (1 - Decimal(linea["descuento"]))
                ).quantize(
                    Decimal("0.01"),
                    rounding=ROUND_HALF_UP,
                )
                lineas.append(
                    (
                        pedido["pedido_id"],
                        DIA,
                        pedido["canal"],
                        pedido["estado"],
                        str(importe),
                    )
                )
        hook.insert_rows(
            table="parte_temporal",
            rows=lineas,
            target_fields=["pedido_id", "dia", "canal", "estado", "importe"],
        )
        print(f"Filas cargadas: {len(lineas)}")

    @teardown
    def borrar_tabla():
        PostgresHook(postgres_conn_id="brujula").run("DROP TABLE IF EXISTS parte_temporal")

    crear_tabla() >> cargar_dia() >> borrar_tabla()


limpieza()
