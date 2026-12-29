import csv
from datetime import datetime
from decimal import Decimal

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import task

DATOS = "/opt/airflow/datos"

CREAR = """
CREATE TABLE IF NOT EXISTS ventas (
    pedido_id integer PRIMARY KEY,
    dia date NOT NULL,
    canal text NOT NULL,
    estado text NOT NULL,
    importe numeric(10, 2) NOT NULL
)
"""


@task
def cargar_ventas():
    importes = {}
    with open(f"{DATOS}/lineas_pedido.csv", encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            unidades = Decimal(linea["unidades"])
            precio = Decimal(linea["precio"])
            descuento = Decimal(linea["descuento"])
            pedido = linea["pedido_id"]
            importe = unidades * precio * (1 - descuento)
            importes[pedido] = importes.get(pedido, Decimal("0")) + importe

    filas = []
    with open(f"{DATOS}/pedidos.csv", encoding="utf-8") as f:
        for pedido in csv.DictReader(f):
            importe = importes.get(pedido["pedido_id"], Decimal("0"))
            dia = datetime.fromisoformat(pedido["fecha"]).date()
            filas.append((
                int(pedido["pedido_id"]),
                dia,
                pedido["canal"],
                pedido["estado"],
                importe.quantize(Decimal("0.01")),
            ))

    hook = PostgresHook(postgres_conn_id="brujula")
    hook.run(CREAR)
    hook.run("TRUNCATE ventas")
    hook.insert_rows(
        table="ventas",
        rows=filas,
        target_fields=["pedido_id", "dia", "canal", "estado", "importe"],
    )
    return len(filas)
