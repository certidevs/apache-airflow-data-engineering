"""Solución de la práctica 2 (Módulo 1)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="revision_almacen", schedule=None, tags=["practica"])
def revision_almacen():
    @task
    def validar_lineas():
        print("Validando líneas")

    @task
    def calcular_unidades():
        print("Calculando unidades")

    @task
    def avisar_almacen():
        print("Avisando al almacén")

    validar_lineas() >> calcular_unidades() >> avisar_almacen()


revision_almacen()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["revision_almacen"]
    assert d.get_task("validar_lineas").downstream_task_ids == {"calcular_unidades"}
    assert d.get_task("calcular_unidades").downstream_task_ids == {"avisar_almacen"}
    assert d.get_task("avisar_almacen").downstream_task_ids == set()
    print("OK: las tres tareas están en el orden esperado.")
