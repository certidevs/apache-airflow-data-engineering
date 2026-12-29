"""Solución de la práctica 2 (Módulo 9)."""

from datetime import timedelta

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


def avisar_fallo(context) -> None:
    print("Fallo en tarea:", context.get("task_instance"))


@dag(
    dag_id="carga_critica",
    schedule=None,
    dagrun_timeout=timedelta(minutes=30),
    default_args={"on_failure_callback": avisar_fallo},
    tags=["produccion"],
)
def carga_critica():
    @task
    def publicar():
        return "ok"

    publicar()


carga_critica()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["carga_critica"]
    assert d.dagrun_timeout == timedelta(minutes=30)
    callbacks = d.get_task("publicar").on_failure_callback
    if not isinstance(callbacks, (list, tuple)):
        callbacks = [callbacks] if callbacks else []
    assert any(getattr(cb, "__name__", None) == "avisar_fallo" for cb in callbacks)
    print("OK: timeout y callback de fallo configurados en el DAG.")
