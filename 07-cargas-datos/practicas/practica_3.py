"""Práctica 3 (Módulo 7): enlaza dos DAG mediante un Asset.

Enunciado:
Define un `Asset("postgres://postgres:5432/brujula/public/ventas_diarias")` compartido.
  - En `productor_ventas`, la tarea `publicar` debe declararlo en `outlets=[VENTAS]`.
  - En `consumidor_informe`, el DAG debe planificarse con `schedule=[VENTAS]`.

Ejecuta:
    uv run python 07-cargas-datos/practicas/practica_3.py
"""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import Asset, dag, task

VENTAS = Asset("postgres://postgres:5432/brujula/public/ventas_diarias")


@dag(dag_id="productor_ventas", schedule=None, tags=["practica"])
def productor_ventas():
    # TODO: añade outlets=[VENTAS] al decorador @task
    @task
    def publicar():
        print("Publicadas ventas diarias")

    publicar()


# TODO: sustituye schedule=None por schedule=[VENTAS]
@dag(dag_id="consumidor_informe", schedule=None, tags=["practica"])
def consumidor_informe():
    @task
    def generar_informe():
        print("Generando informe")

    generar_informe()


productor_ventas()
consumidor_informe()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    prod = bag.dags["productor_ventas"].get_task("publicar")
    assert any(getattr(o, "uri", None) == VENTAS.uri for o in (prod.outlets or [])), (
        "La tarea 'publicar' debe declarar outlets=[VENTAS]."
    )
    cons = bag.dags["consumidor_informe"]
    assert cons.schedule == [VENTAS], (
        "El DAG 'consumidor_informe' debe usar schedule=[VENTAS]."
    )
    print("OK: productor y consumidor enlazados por Asset.")
