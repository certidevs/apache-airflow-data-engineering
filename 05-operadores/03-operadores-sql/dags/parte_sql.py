import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

import pendulum
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")


def operador_sql(**kwargs):
    return SQLExecuteQueryOperator(conn_id="brujula", **kwargs)


@dag(
    dag_id="parte_sql",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula", "sql"],
)
def parte_sql():
    crear = operador_sql(task_id="crear_ventas", sql="sql/crear_ventas.sql")

    @task
    def ventas_del_dia() -> dict:
        pedidos = {
            p["pedido_id"]: p
            for p in csv.DictReader((DATOS / "pedidos.csv").open(encoding="utf-8"))
            if p["fecha"].startswith("2025-03-10")
        }
        importes: dict[str, Decimal] = defaultdict(Decimal)
        for linea in csv.DictReader((DATOS / "lineas_pedido.csv").open(encoding="utf-8")):
            if linea["pedido_id"] in pedidos:
                importes[linea["pedido_id"]] += (
                    Decimal(linea["unidades"]) * Decimal(linea["precio"]) * (1 - Decimal(linea["descuento"]))
                )
        parametros: dict[str, object] = {}
        for i, (pid, p) in enumerate(sorted(pedidos.items())):
            parametros[f"p{i}"] = int(pid)
            parametros[f"d{i}"] = "2025-03-10"
            parametros[f"c{i}"] = p["canal"]
            parametros[f"e{i}"] = p["estado"]
            parametros[f"v{i}"] = str(importes[pid].quantize(Decimal("0.01")))
        return parametros

    insertar = operador_sql(
        task_id="insertar_ventas",
        sql="sql/insertar_ventas.sql",
        parameters=ventas_del_dia(),
    )

    consultar = operador_sql(
        task_id="consultar_web",
        sql="sql/consultar_ventas.sql",
        parameters={"canal": "Web", "dia": "2025-03-10"},
    )

    @task
    def resumir(filas: list[tuple]):
        print(f"{len(filas)} ventas de Web el 10 de marzo: {filas}")

    crear >> insertar >> consultar >> resumir(consultar.output)


parte_sql()
