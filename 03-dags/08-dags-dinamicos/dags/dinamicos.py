import csv
from pathlib import Path

import yaml
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")

with Path("/opt/airflow/dags/plan.yaml").open(encoding="utf-8") as f:
    PLAN = yaml.safe_load(f)["ficheros"]


def crear_dag(nombre: str):
    corto = Path(nombre).stem

    @dag(dag_id=f"cargar_{corto}", schedule=None, tags=["brujula", "dinamicos"])
    def definicion():
        @task
        def contar():
            with (DATOS / nombre).open(encoding="utf-8") as f:
                n = sum(1 for _ in csv.DictReader(f))
            salida = Path(f"/opt/airflow/trabajo/recuento_{corto}.txt")
            salida.write_text(f"{nombre}: {n} filas\n", encoding="utf-8")

        contar()

    definicion()


for nombre in PLAN:
    crear_dag(nombre)
