"""Solución de la práctica 1 (Módulo 1)."""

from collections import Counter

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="catalogo_categorias", schedule=None, tags=["practica"])
def catalogo_categorias():
    @task
    def leer_catalogo() -> list[str]:
        return ["mochilas", "calzado", "mochilas", "tiendas"]

    @task
    def contar_categorias(categorias: list[str]) -> dict[str, int]:
        return dict(Counter(categorias))

    contar_categorias(leer_catalogo())


catalogo_categorias()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar el DAG: {bag.import_errors}"
    assert "catalogo_categorias" in bag.dags
    d = bag.dags["catalogo_categorias"]
    assert {"leer_catalogo", "contar_categorias"} <= set(d.task_ids)
    assert "contar_categorias" in d.get_task("leer_catalogo").downstream_task_ids
    print("OK: DAG catalogo_categorias registrado y conectado correctamente.")
