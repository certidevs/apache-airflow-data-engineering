"""Solución de la práctica 3 (Módulo 7)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import Asset, dag, task

VENTAS = Asset("postgres://postgres:5432/brujula/public/ventas_diarias")


@dag(dag_id="productor_ventas", schedule=None, tags=["practica"])
def productor_ventas():
    @task(outlets=[VENTAS])
    def publicar():
        print("Publicadas ventas diarias")

    publicar()


@dag(dag_id="consumidor_informe", schedule=[VENTAS], tags=["practica"])
def consumidor_informe():
    @task
    def generar_informe():
        print("Generando informe")

    generar_informe()


productor_ventas()
consumidor_informe()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    prod = bag.dags["productor_ventas"].get_task("publicar")
    assert any(getattr(o, "uri", None) == VENTAS.uri for o in (prod.outlets or []))
    cons = bag.dags["consumidor_informe"]
    assert cons.schedule == [VENTAS]
    print("OK: productor y consumidor enlazados por Asset.")
