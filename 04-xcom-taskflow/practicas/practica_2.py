"""Práctica 2 (Módulo 4): agrupa las tareas de limpieza con TaskGroup.

Enunciado:
Agrupa `quitar_duplicados` y `validar_precios` dentro de un `TaskGroup` con
`group_id="limpieza"`, y asegúrate de que `quitar_duplicados` va antes que
`validar_precios`. La tarea final `publicar` debe depender del grupo.

Ejecuta:
    uv run python 04-xcom-taskflow/practicas/practica_2.py
"""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import TaskGroup, dag, task


@dag(dag_id="etl_agrupado", schedule=None, tags=["practica"])
def etl_agrupado():
    @task
    def quitar_duplicados():
        return ["ok"]

    @task
    def validar_precios():
        return ["ok"]

    @task
    def publicar():
        print("Publicado")

    # TODO: mete quitar_duplicados y validar_precios dentro de TaskGroup("limpieza")
    _ = TaskGroup
    quitar_duplicados() >> validar_precios() >> publicar()


etl_agrupado()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["etl_agrupado"]
    esperadas = {"limpieza.quitar_duplicados", "limpieza.validar_precios", "publicar"}
    assert set(d.task_ids) == esperadas, (
        f"Se esperaban las tareas {sorted(esperadas)}, encontradas: {sorted(d.task_ids)}"
    )
    assert "publicar" in d.get_task("limpieza.validar_precios").downstream_task_ids
    print("OK: TaskGroup 'limpieza' creado y conectado.")
