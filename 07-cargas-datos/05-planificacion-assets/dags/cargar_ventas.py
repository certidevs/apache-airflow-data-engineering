"""Carga un día en ventas, lo revisa y avisa con un asset."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

import pendulum
from airflow.providers.common.sql.operators.sql import SQLTableCheckOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import Asset, dag, task

DATOS = Path("/opt/airflow/datos")


def filas_del_dia(dia: str) -> list[tuple]:
    importes = defaultdict(Decimal)
    with (DATOS / "lineas_pedido.csv").open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    with (DATOS / "pedidos.csv").open(encoding="utf-8") as f:
        return [(int(p["pedido_id"]), dia, p["canal"], p["estado"],
                 importes[p["pedido_id"]].quantize(Decimal("0.01")))
                for p in csv.DictReader(f)
                if p["fecha"].startswith(dia) and p["estado"] != "Cancelado"]


@dag(schedule=None,
     start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
     tags=["brujula"])
def cargar_ventas():
    @task
    def cargar(dia: str):
        with PostgresHook(postgres_conn_id="brujula").get_conn() as conn:
            conn.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)", filas_del_dia(dia))

    revisar_dia = SQLTableCheckOperator(
        task_id="revisar_dia",
        table="ventas",
        conn_id="brujula",
        partition_clause="dia = '{{ ds }}'",
        checks={"hay_pedidos": {"check_statement": "COUNT(*) > 0"}})

    @task(outlets=[Asset("ventas")])
    def anunciar():
        print("ventas actualizadas")

    cargar("{{ ds }}") >> revisar_dia >> anunciar()


cargar_ventas()
