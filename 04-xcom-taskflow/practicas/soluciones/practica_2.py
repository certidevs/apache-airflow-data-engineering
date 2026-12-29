"""Solución de la práctica 2 (Módulo 4)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import TaskGroup, dag, task


@dag(dag_id="etl_agrupado", schedule=None, tags=["practica"])
def etl_agrupado():
    @task
    def publicar():
        print("Publicado")

    with TaskGroup(group_id="limpieza") as limpieza:
        @task
        def quitar_duplicados():
            return ["ok"]

        @task
        def validar_precios():
            return ["ok"]

        quitar_duplicados() >> validar_precios()

    limpieza >> publicar()


etl_agrupado()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["etl_agrupado"]
    assert set(d.task_ids) == {"limpieza.quitar_duplicados", "limpieza.validar_precios", "publicar"}
    assert "publicar" in d.get_task("limpieza.validar_precios").downstream_task_ids
    print("OK: TaskGroup 'limpieza' creado y conectado.")
