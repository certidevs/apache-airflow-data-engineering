"""Práctica 1 (Módulo 1): registra tu primer DAG de catálogo.

Enunciado:
En Brújula quieren contar cuántos productos hay por categoría. Completa el DAG
`catalogo_categorias` con dos tareas:
  - `leer_catalogo`: lee los nombres de categoría.
  - `contar_categorias`: recibe la lista y devuelve un diccionario de conteos.

No olvides la llamada final para que Airflow descubra el DAG.

Ejecuta:
    uv run python 01-fundamentos/practicas/practica_1.py
"""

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

    # TODO: conecta leer_catalogo() con contar_categorias(...)
    pass


# TODO: llama a catalogo_categorias() para registrar el DAG


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar el DAG: {bag.import_errors}"
    assert "catalogo_categorias" in bag.dags, (
        "Airflow no encuentra el DAG 'catalogo_categorias'. ¿Has llamado a la función al final?"
    )
    d = bag.dags["catalogo_categorias"]
    assert {"leer_catalogo", "contar_categorias"} <= set(d.task_ids), (
        f"Faltan tareas en el DAG. Encontradas: {d.task_ids}"
    )
    assert "contar_categorias" in d.get_task("leer_catalogo").downstream_task_ids, (
        "La tarea 'contar_categorias' debe depender de 'leer_catalogo'."
    )
    print("OK: DAG catalogo_categorias registrado y conectado correctamente.")
