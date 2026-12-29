"""Solución de la práctica 3 (Módulo 1)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="cierre_sin_ciclo", schedule=None, tags=["practica"])
def cierre_sin_ciclo():
    @task
    def extraer():
        return 1

    @task
    def limpiar():
        return 2

    @task
    def publicar():
        return 3

    t1 = extraer()
    t2 = limpiar()
    t3 = publicar()
    t1 >> t2 >> t3


cierre_sin_ciclo()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["cierre_sin_ciclo"]
    assert d.get_task("extraer").downstream_task_ids == {"limpiar"}
    assert d.get_task("limpiar").downstream_task_ids == {"publicar"}
    assert d.get_task("publicar").downstream_task_ids == set()
    print("OK: grafo acíclico válido.")
