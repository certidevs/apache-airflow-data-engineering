"""Las filas de ventas de un día, leídas de los CSV de Brújula."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

PEDIDOS = Path("/opt/airflow/datos/pedidos.csv")
LINEAS = Path("/opt/airflow/datos/lineas_pedido.csv")


def filas_del_dia(dia: str) -> list[tuple]:
    importes = defaultdict(Decimal)
    with LINEAS.open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    with PEDIDOS.open(encoding="utf-8") as f:
        return [
            (int(p["pedido_id"]), dia, p["canal"], p["estado"],
             importes[p["pedido_id"]].quantize(Decimal("0.01")))
            for p in csv.DictReader(f) if p["fecha"].startswith(dia)
        ]
