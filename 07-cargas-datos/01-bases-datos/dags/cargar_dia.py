"""Carga un día de pedidos en la tabla ventas de la base brujula."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

PEDIDOS = Path("/opt/airflow/datos/pedidos.csv")
LINEAS = Path("/opt/airflow/datos/lineas_pedido.csv")
CENTIMOS = Decimal("0.01")


def filas_del_dia(dia: str) -> list[tuple]:
    importes = defaultdict(Decimal)
    with LINEAS.open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    with PEDIDOS.open(encoding="utf-8") as f:
        return [
            (int(p["pedido_id"]), dia, p["canal"], p["estado"],
             importes[p["pedido_id"]].quantize(CENTIMOS))
            for p in csv.DictReader(f) if p["fecha"].startswith(dia)
        ]


@dag(schedule=None, tags=["brujula"])
def cargar_dia():
    @task
    def crear_tabla():
        PostgresHook(postgres_conn_id="brujula").run("""
            CREATE TABLE IF NOT EXISTS ventas (
                pedido_id integer,
                dia date,
                canal text,
                estado text,
                importe numeric(10, 2)
            )""")

    @task
    def cargar(dia: str):
        PostgresHook(postgres_conn_id="brujula").insert_rows(
            "ventas", filas_del_dia(dia),
            target_fields=["pedido_id", "dia", "canal", "estado", "importe"])

    crear_tabla() >> cargar("{{ ds }}")


cargar_dia()
