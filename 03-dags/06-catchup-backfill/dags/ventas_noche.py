import csv
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")


def crear(dag_id: str, ponerse_al_dia: bool):
    @dag(
        dag_id=dag_id,
        schedule="0 23 * * *",
        start_date=pendulum.datetime(2025, 3, 3, tz="Europe/Madrid"),
        end_date=pendulum.datetime(2025, 3, 9, 23, tz="Europe/Madrid"),
        catchup=ponerse_al_dia,
        tags=["brujula", "catchup"],
    )
    def definicion():
        @task
        def cargar(ds: str):
            with DATOS.open(encoding="utf-8") as fichero:
                n = sum(p["fecha"].startswith(ds) for p in csv.DictReader(fichero))
            destino = Path(f"/opt/airflow/trabajo/{dag_id}_{ds}.txt")
            destino.write_text(f"{ds}: {n} pedidos\n")

        cargar()

    definicion()


crear("ventas_con_catchup", True)
crear("ventas_sin_catchup", False)
