"""Solución de la práctica 2 (Módulo 3)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task
from airflow.task.trigger_rule import TriggerRule


@dag(dag_id="revision_stock", schedule=None, tags=["practica"])
def revision_stock():
    @task.branch
    def decidir(unidades: int = 4) -> str:
        return "reposicion_urgente" if unidades < 5 else "reposicion_normal"

    @task
    def reposicion_urgente():
        print("Aviso urgente")

    @task
    def reposicion_normal():
        print("Pedido estándar")

    @task(trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS)
    def cerrar_parte():
        print("Parte cerrado")

    ruta = decidir()
    urgente = reposicion_urgente()
    normal = reposicion_normal()
    cierre = cerrar_parte()

    ruta >> [urgente, normal] >> cierre


revision_stock()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["revision_stock"]
    cierre = d.get_task("cerrar_parte")
    assert cierre.upstream_task_ids == {"reposicion_urgente", "reposicion_normal"}
    regla = getattr(cierre.trigger_rule, "value", str(cierre.trigger_rule))
    assert regla == "none_failed_min_one_success"
    print("OK: rama y regla de disparo configuradas.")
