"""Esqueleto de pipeline ETL idempotente con lógica separada de la orquestación."""

from __future__ import annotations

import csv
import os
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

DATOS = Path(os.environ.get("BRUJULA_DATOS", "/opt/airflow/datos"))


def calcular_resumen_dia(dia: str, carpeta: Path = DATOS) -> dict[str, str]:
    """Calcula el importe total por canal para un día concreto usando Decimal."""
    with (carpeta / "pedidos.csv").open(encoding="utf-8", newline="") as f:
        canal_por_pedido = {
            p["pedido_id"]: p["canal"]
            for p in csv.DictReader(f)
            if p["fecha"].startswith(dia)
        }

    totales: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    with (carpeta / "lineas_pedido.csv").open(encoding="utf-8", newline="") as f:
        for linea in csv.DictReader(f):
            canal = canal_por_pedido.get(linea["pedido_id"])
            if canal is None:
                continue
            importe = (
                Decimal(linea["unidades"])
                * Decimal(linea["precio"])
                * (Decimal("1") - Decimal(linea["descuento"]))
            )
            totales[canal] += importe

    return {
        canal: str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        for canal, total in sorted(totales.items())
    }


def validar_resumen(resumen: dict[str, str]) -> dict[str, str]:
    """Rechaza resúmenes vacíos o con importes negativos."""
    if not resumen:
        raise ValueError("El resumen del día está vacío.")
    for canal, importe in resumen.items():
        if Decimal(importe) < 0:
            raise ValueError(f"Importe negativo en el canal {canal}: {importe}")
    return resumen


def guardar_resumen(dia: str, resumen: dict[str, str], salida: Path) -> Path:
    """Escribe el resumen de forma repetible: ejecutar dos veces deja el mismo fichero."""
    salida.mkdir(parents=True, exist_ok=True)
    destino = salida / f"resumen-{dia}.csv"
    temporal = salida / f".resumen-{dia}.csv.tmp"
    with temporal.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["dia", "canal", "importe"])
        for canal, importe in sorted(resumen.items()):
            escritor.writerow([dia, canal, importe])
    temporal.replace(destino)
    return destino


@dag(
    dag_id="esqueleto_pipeline_diario",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["plantilla", "brujula"],
    default_args={"retries": 2},
)
def esqueleto_pipeline_diario():
    @task
    def extraer(dia: str = "2025-03-10") -> dict[str, str]:
        return calcular_resumen_dia(dia, DATOS)

    @task
    def comprobar(resumen: dict[str, str]) -> dict[str, str]:
        return validar_resumen(resumen)

    @task
    def publicar(resumen: dict[str, str], dia: str = "2025-03-10") -> str:
        carpeta = Path(os.environ.get("BRUJULA_SALIDA", "/opt/airflow/trabajo"))
        return str(guardar_resumen(dia, resumen, carpeta))

    publicar(comprobar(extraer()))


esqueleto_pipeline_diario()
