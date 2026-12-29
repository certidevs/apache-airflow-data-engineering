"""Carga las ventas de cada día. De momento, los cancelados suman como venta."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")
CANCELADOS_SUMAN = True


def filas_del_dia(dia: str) -> list[tuple]:
    importes = defaultdict(Decimal)
    with (DATOS / "lineas_pedido.csv").open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    filas = []
    with (DATOS / "pedidos.csv").open(encoding="utf-8") as f:
        for p in csv.DictReader(f):
            if not p["fecha"].startswith(dia):
                continue
            importe = importes[p["pedido_id"]].quantize(Decimal("0.01"))
            if p["estado"] == "Cancelado" and not CANCELADOS_SUMAN:
                importe = Decimal("0.00")
            filas.append((int(p["pedido_id"]), dia, p["canal"], p["estado"], importe))
    return filas


@dag(
    schedule="0 6 * * *",
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def ventas_dia():
    @task
    def cargar(dia: str):
        with PostgresHook(postgres_conn_id="brujula").get_conn() as conn:
            conn.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)", filas_del_dia(dia))

    cargar("{{ ds }}")


ventas_dia()
