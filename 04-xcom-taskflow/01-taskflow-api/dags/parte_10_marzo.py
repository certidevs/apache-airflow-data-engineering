"""El parte del 10 de marzo de 2025: qué vendió Brújula por canal."""
import csv
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from datetime import timedelta
from pathlib import Path

import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")
PARTE = Path("/opt/airflow/trabajo/parte.txt")
DIA = "2025-03-10"
CENT = Decimal("0.01")


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula"],
)
def parte_10_marzo():
    @task(
        retries=1,
        retry_delay=timedelta(minutes=1),
        execution_timeout=timedelta(minutes=10),
    )
    def leer_dia() -> dict[str, dict]:
        with (DATOS / "pedidos.csv").open(encoding="utf-8") as f:
            return {
                p["pedido_id"]: p
                for p in csv.DictReader(f)
                if p["fecha"].startswith(DIA)
            }

    @task
    def importe_por_canal(pedidos: dict[str, dict]) -> dict[str, str]:
        totales: dict[str, Decimal] = defaultdict(Decimal)
        with (DATOS / "lineas_pedido.csv").open(encoding="utf-8") as f:
            for linea in csv.DictReader(f):
                if linea["pedido_id"] in pedidos:
                    importe = (
                        Decimal(linea["unidades"])
                        * Decimal(linea["precio"])
                        * (1 - Decimal(linea["descuento"]))
                    ).quantize(CENT, rounding=ROUND_HALF_UP)
                    totales[pedidos[linea["pedido_id"]]["canal"]] += importe
        return {canal: str(total) for canal, total in sorted(totales.items())}

    @task(multiple_outputs=True)
    def resumen_dia(pedidos: dict, importes: dict[str, str]) -> dict:
        return {
            "pedidos": len(pedidos),
            "importe_total": str(sum((Decimal(v) for v in importes.values()), Decimal())),
        }

    @task
    def avisar_pedidos(pedidos: int):
        print(f"Pedidos del {DIA}: {pedidos}")

    @task
    def avisar_total(importe_total: str):
        print(f"Importe total: {importe_total} euros")

    @task
    def escribir_parte(importes: dict[str, str]):
        lineas = [f"Pedidos del {DIA}"]
        lineas.extend(
            f"{canal}: {importe} euros"
            for canal, importe in sorted(importes.items())
        )
        total = sum((Decimal(v) for v in importes.values()), Decimal())
        lineas.append(f"Total: {total} euros")
        PARTE.write_text("\n".join(lineas) + "\n", encoding="utf-8")

    mostrar_parte = BashOperator(
        task_id="mostrar_parte",
        bash_command="cat /opt/airflow/trabajo/parte.txt",
    )

    pedidos = leer_dia()
    importes = importe_por_canal(pedidos)
    resumen = resumen_dia(pedidos, importes)
    avisar_pedidos(resumen["pedidos"])
    avisar_total(resumen["importe_total"])
    escribir_parte(importes) >> mostrar_parte


parte_10_marzo()
