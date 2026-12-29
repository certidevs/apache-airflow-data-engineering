import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")
DIA = "2025-03-10"


@dag(schedule=None, tags=["brujula", "hooks"])
def cargar_con_hook():
    @task
    def crear_tabla():
        hook = PostgresHook(postgres_conn_id="brujula")
        hook.run(
            "CREATE TABLE IF NOT EXISTS ventas ("
            "pedido_id integer PRIMARY KEY, dia date NOT NULL, canal text NOT NULL, "
            "estado text NOT NULL, importe numeric(10,2) NOT NULL)"
        )

    @task
    def cargar_dia():
        hook = PostgresHook(postgres_conn_id="brujula")
        with (DATOS / "pedidos.csv").open(encoding="utf-8") as f:
            pedidos = [p for p in csv.DictReader(f) if p["fecha"].startswith(DIA)]
        importes = defaultdict(Decimal)
        with (DATOS / "lineas_pedido.csv").open(encoding="utf-8") as f:
            for linea in csv.DictReader(f):
                bruto = int(linea["unidades"]) * Decimal(linea["precio"])
                importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
        filas = [
            (int(p["pedido_id"]), DIA, p["canal"], p["estado"], importes[p["pedido_id"]])
            for p in pedidos
        ]
        hook.run("DELETE FROM ventas WHERE dia = %s", parameters=(DIA,))
        hook.insert_rows(
            table="ventas",
            rows=filas,
            target_fields=["pedido_id", "dia", "canal", "estado", "importe"],
        )

    @task
    def comprobar():
        hook = PostgresHook(postgres_conn_id="brujula")
        total = hook.get_first(
            "SELECT COUNT(*), SUM(importe) FROM ventas WHERE dia = %s", parameters=(DIA,)
        )
        canales = hook.get_records(
            "SELECT canal, COUNT(*) FROM ventas "
            "WHERE dia = %s GROUP BY canal ORDER BY canal",
            parameters=(DIA,),
        )
        print(f"Pedidos: {total[0]}. Importe: {total[1]}. Por canal: {canales}")

    crear_tabla() >> cargar_dia() >> comprobar()


cargar_con_hook()
