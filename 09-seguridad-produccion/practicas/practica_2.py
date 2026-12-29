"""Práctica 2 (Módulo 9): configura un callback de fallo y timeout en el DAG.

Enunciado:
En `carga_critica`, añade:
  - `dagrun_timeout=timedelta(minutes=30)` para evitar ejecuciones colgadas.
  - `on_failure_callback=avisar_fallo` en `default_args` para registrar el fallo
    de cualquier tarea.

Ejecuta:
    uv run python 09-seguridad-produccion/practicas/practica_2.py
"""

from datetime import timedelta

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


def avisar_fallo(context) -> None:
    print("Fallo en tarea:", context.get("task_instance"))


# TODO: añade dagrun_timeout=timedelta(minutes=30) y default_args={"on_failure_callback": avisar_fallo}
@dag(dag_id="carga_critica", schedule=None, tags=["produccion"])
def carga_critica():
    @task
    def publicar():
        return "ok"

    publicar()


carga_critica()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["carga_critica"]
    assert d.dagrun_timeout == timedelta(minutes=30), (
        "Configura dagrun_timeout=timedelta(minutes=30)."
    )
    callbacks = d.get_task("publicar").on_failure_callback
    if not isinstance(callbacks, (list, tuple)):
        callbacks = [callbacks] if callbacks else []
    assert any(getattr(cb, "__name__", None) == "avisar_fallo" for cb in callbacks), (
        "Añade on_failure_callback=avisar_fallo en default_args."
    )
    print("OK: timeout y callback de fallo configurados en el DAG.")
