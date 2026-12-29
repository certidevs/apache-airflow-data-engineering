"""Práctica 2 (Módulo 1): ordena tres tareas en cadena con >>.

Enunciado:
En `revision_almacen` las tres tareas ya existen, pero están sueltas. Declara el
orden exacto: `validar_lineas` -> `calcular_unidades` -> `avisar_almacen`.

Ejecuta:
    uv run python 01-fundamentos/practicas/practica_2.py
"""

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

    # TODO: enlaza las tres tareas con >> en el orden indicado
    validar_lineas()
    calcular_unidades()
    avisar_almacen()


revision_almacen()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["revision_almacen"]
    assert d.get_task("validar_lineas").downstream_task_ids == {"calcular_unidades"}, (
        "validar_lineas debe ir inmediatamente antes de calcular_unidades."
    )
    assert d.get_task("calcular_unidades").downstream_task_ids == {"avisar_almacen"}, (
        "calcular_unidades debe ir inmediatamente antes de avisar_almacen."
    )
    assert d.get_task("avisar_almacen").downstream_task_ids == set(), (
        "avisar_almacen debe ser la tarea final."
    )
    print("OK: las tres tareas están en el orden esperado.")
