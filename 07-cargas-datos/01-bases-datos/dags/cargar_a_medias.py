"""Una carga que falla a mitad: confirmando cada fila y en una transacción."""
import csv
from collections.abc import Iterator
from contextlib import closing
from decimal import Decimal
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

PEDIDOS = Path("/opt/airflow/datos/pedidos.csv")
LINEAS = Path("/opt/airflow/trabajo/lineas_rotas.csv")
DIA = "2025-03-10"


def importes_uno_a_uno() -> Iterator[tuple]:
    lineas: dict[str, list[dict]] = {}
    with LINEAS.open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            lineas.setdefault(linea["pedido_id"], []).append(linea)
    with PEDIDOS.open(encoding="utf-8") as f:
        pedidos = [p["pedido_id"] for p in csv.DictReader(f)
                   if p["fecha"].startswith(DIA)]
    for pedido_id in pedidos:
        importe = sum(
            int(x["unidades"]) * Decimal(x["precio"]) * (1 - Decimal(x["descuento"]))
            for x in lineas[pedido_id]
        )
        yield int(pedido_id), importe.quantize(Decimal("0.01"))


@dag(schedule=None, tags=["brujula"])
def cargar_a_medias():
    @task
    def preparar():
        hook = PostgresHook(postgres_conn_id="brujula")
        for tabla in ("ventas_sin", "ventas_con"):
            hook.run([f"DROP TABLE IF EXISTS {tabla}",
                      f"CREATE TABLE {tabla} (pedido_id integer, importe numeric(10, 2))"])

    @task
    def sin_transaccion():
        with closing(PostgresHook(postgres_conn_id="brujula").get_conn()) as conn:
            conn.autocommit = True
            for fila in importes_uno_a_uno():
                conn.execute("INSERT INTO ventas_sin VALUES (%s, %s)", fila)

    @task
    def en_una_transaccion():
        with PostgresHook(postgres_conn_id="brujula").get_conn() as conn:
            for fila in importes_uno_a_uno():
                conn.execute("INSERT INTO ventas_con VALUES (%s, %s)", fila)

    preparar() >> [sin_transaccion(), en_una_transaccion()]


cargar_a_medias()
