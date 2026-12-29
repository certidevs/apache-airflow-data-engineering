import csv
from pathlib import Path

from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")
TRABAJO = Path("/opt/airflow/trabajo")


def pedidos_del_dia(ds: str) -> int:
    with DATOS.open(encoding="utf-8") as fichero:
        return sum(1 for p in csv.DictReader(fichero) if p["fecha"].startswith(ds))


@dag(schedule=None, tags=["brujula", "ramas"])
def ramas():
    @task.branch
    def elegir(ds: str) -> str:
        return "cargar" if pedidos_del_dia(ds) else "avisar"

    @task
    def cargar(ds: str):
        (TRABAJO / f"dia-{ds}.txt").write_text(f"Pedidos del {ds}: {pedidos_del_dia(ds)}\n")

    @task
    def avisar(ds: str):
        (TRABAJO / f"dia-{ds}.txt").write_text(f"Sin pedidos el {ds}\n")

    @task(trigger_rule="none_failed_min_one_success")
    def cerrar(ds: str):
        print((TRABAJO / f"dia-{ds}.txt").read_text())

    elegir() >> [cargar(), avisar()] >> cerrar()


ramas()
