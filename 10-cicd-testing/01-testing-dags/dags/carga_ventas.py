import csv
import os
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import BaseOperator, dag, task

DATOS = Path(os.environ.get("BRUJULA_DATOS", "/opt/airflow/datos"))
CONN_ID = "brujula"

SQL_CREAR = """
CREATE TABLE IF NOT EXISTS ventas (
    pedido_id integer NOT NULL,
    dia date NOT NULL,
    canal text NOT NULL,
    estado text NOT NULL,
    importe numeric(10, 2) NOT NULL
)
"""


def calcular_importe(lineas: list[dict]) -> Decimal:
    bruto = sum(
        Decimal(linea["unidades"])
        * Decimal(linea["precio"])
        * (Decimal("1") - Decimal(linea["descuento"]))
        for linea in lineas
    )
    return bruto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def leer_ventas_dia(dia: str, carpeta: Path = DATOS) -> list[dict]:
    with (carpeta / "pedidos.csv").open(encoding="utf-8") as f:
        pedidos = {
            fila["pedido_id"]: fila
            for fila in csv.DictReader(f)
            if fila["fecha"].startswith(dia)
        }

    lineas_por_pedido: dict[str, list[dict]] = {}
    with (carpeta / "lineas_pedido.csv").open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            pid = linea["pedido_id"]
            if pid not in pedidos:
                continue
            lineas_por_pedido.setdefault(pid, []).append(linea)

    filas = []
    for pid, p in sorted(pedidos.items()):
        importe = calcular_importe(lineas_por_pedido.get(pid, []))
        filas.append({
            "pedido_id": int(pid),
            "dia": dia,
            "canal": p["canal"],
            "estado": p["estado"],
            "importe": importe,
        })
    return filas


def contar_ventas_guardadas(dia: str, conn_id: str = CONN_ID) -> int:
    hook = PostgresHook(postgres_conn_id=conn_id)
    fila = hook.get_first(
        "SELECT count(*) FROM ventas WHERE dia = %s",
        parameters=(dia,),
    )
    return int(fila[0])


def cargar_en_postgres(filas: list[dict], dia: str, conn_id: str = CONN_ID) -> int:
    hook = PostgresHook(postgres_conn_id=conn_id)
    with hook.get_conn() as conn, conn.cursor() as cur:
        cur.execute(SQL_CREAR)
        cur.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
        cur.executemany(
            """
            INSERT INTO ventas (pedido_id, dia, canal, estado, importe)
            VALUES (%s, %s, %s, %s, %s)
            """,
            [
                (f["pedido_id"], f["dia"], f["canal"], f["estado"], f["importe"])
                for f in filas
            ],
        )
    return len(filas)


class ControlFilasOperator(BaseOperator):
    def __init__(self, *, filas: int, min_filas: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.filas = filas
        self.min_filas = min_filas

    def execute(self, context) -> int:
        if self.filas < self.min_filas:
            raise ValueError(
                f"Se esperaban al menos {self.min_filas} filas, hay {self.filas}"
            )
        return self.filas


@dag(
    dag_id="carga_ventas",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula"],
    default_args={"retries": 1},
)
def carga_ventas():
    @task
    def extraer_ventas(dia: str = "2025-03-10") -> list[dict]:
        filas = leer_ventas_dia(dia)
        return [{**f, "importe": str(f["importe"])} for f in filas]

    @task
    def revisar_ventas(filas: list[dict]) -> list[dict]:
        if not filas:
            raise ValueError("No hay pedidos para el día indicado")
        for f in filas:
            if Decimal(f["importe"]) < 0:
                raise ValueError(f"Importe negativo en pedido {f['pedido_id']}")
        return filas

    @task
    def publicar_ventas(filas: list[dict], dia: str = "2025-03-10") -> int:
        convertidas = [{**f, "importe": Decimal(f["importe"])} for f in filas]
        return cargar_en_postgres(convertidas, dia)

    datos = extraer_ventas()
    revisadas = revisar_ventas(datos)
    publicar_ventas(revisadas)


carga_ventas()
