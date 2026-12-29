"""Publica un día, pero pregunta a una persona si cambia mucho."""
import csv
from collections import defaultdict
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

import pendulum
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.providers.standard.operators.hitl import ApprovalOperator
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")
PUBLICADO = Path("/opt/airflow/trabajo/publicado.txt")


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
def publicar_con_aprobacion():
    @task
    def cargar(dia: str) -> dict:
        filas = filas_del_dia(dia)
        with PostgresHook(postgres_conn_id="brujula").get_conn() as conn:
            conn.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
            with conn.cursor() as cur:
                cur.executemany("INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)", filas)
        return {"pedidos": len(filas), "total": str(sum(f[4] for f in filas))}

    @task.branch
    def decidir(dia: str, resumen: dict) -> str:
        anterior = pendulum.parse(dia).subtract(days=1).to_date_string()
        [(previo,)] = PostgresHook(postgres_conn_id="brujula").get_records(
            "SELECT sum(importe) FROM ventas WHERE dia = %s", parameters=[anterior])
        if previo and abs(Decimal(resumen["total"]) - previo) / previo <= Decimal("0.5"):
            return "publicar"
        return "pedir_aprobacion"

    pedir_aprobacion = ApprovalOperator(
        task_id="pedir_aprobacion",
        subject="¿Publicar el día {{ ds }}?",
        body="""
- Pedidos: {{ ti.xcom_pull(task_ids='cargar')['pedidos'] }}
- Total: {{ ti.xcom_pull(task_ids='cargar')['total'] }} euros
""",
        response_timeout=timedelta(hours=4),
        defaults="Reject",
        assigned_users=[{"id": "admin", "name": "admin"}])

    @task
    def publicar(dia: str, resumen: dict):
        PUBLICADO.write_text(
            f"Publicado el {dia}: {resumen['total']} euros\n", encoding="utf-8")

    @task
    def publicar_aprobado(dia: str, resumen: dict):
        PUBLICADO.write_text(
            f"Aprobado y publicado el {dia}: {resumen['total']} euros\n", encoding="utf-8")

    resumen = cargar("{{ ds }}")
    eleccion = decidir("{{ ds }}", resumen)
    eleccion >> [publicar("{{ ds }}", resumen), pedir_aprobacion]
    pedir_aprobacion >> publicar_aprobado("{{ ds }}", resumen)


publicar_con_aprobacion()
