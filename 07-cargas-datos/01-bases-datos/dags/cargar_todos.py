"""Carga los dos años de tres formas y cronometra cada una."""
import csv
import time
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

PEDIDOS = Path("/opt/airflow/datos/pedidos.csv")
LINEAS = Path("/opt/airflow/datos/lineas_pedido.csv")
SALIDA = Path("/opt/airflow/trabajo/ventas.tsv")


def todas_las_filas() -> list[tuple]:
    importes = defaultdict(Decimal)
    with LINEAS.open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    with PEDIDOS.open(encoding="utf-8") as f:
        return [
            (int(p["pedido_id"]), p["fecha"][:10], p["canal"], p["estado"],
             importes[p["pedido_id"]].quantize(Decimal("0.01")))
            for p in csv.DictReader(f)
        ]


@dag(schedule=None, tags=["brujula"])
def cargar_todos():
    @task
    def medir():
        hook = PostgresHook(postgres_conn_id="brujula")
        for tabla in ("prueba_fila", "prueba_lotes", "prueba_copy"):
            hook.run([f"DROP TABLE IF EXISTS {tabla}", f"""
                CREATE TABLE {tabla} (
                    pedido_id integer, dia date, canal text,
                    estado text, importe numeric(10, 2))"""])
        filas = todas_las_filas()

        inicio = time.perf_counter()
        with hook.get_conn() as conn:
            for fila in filas:
                conn.execute("INSERT INTO prueba_fila VALUES (%s, %s, %s, %s, %s)", fila)
        print(f"Fila a fila: {len(filas)} filas en {time.perf_counter() - inicio:.3f} s")

        inicio = time.perf_counter()
        hook.insert_rows("prueba_lotes", filas)
        print(f"insert_rows: {len(filas)} filas en {time.perf_counter() - inicio:.3f} s")

        lineas = ("\t".join(str(valor) for valor in fila) for fila in filas)
        SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        inicio = time.perf_counter()
        hook.copy_expert("COPY prueba_copy FROM STDIN", str(SALIDA))
        print(f"COPY:        {len(filas)} filas en {time.perf_counter() - inicio:.3f} s")

    medir()


cargar_todos()
