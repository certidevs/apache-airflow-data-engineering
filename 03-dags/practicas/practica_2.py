"""Práctica 2 (Módulo 3): rama condicional con regla de disparo adecuada.

Enunciado:
En `revision_stock` la tarea `decidir` elige entre `reposicion_urgente` y
`reposicion_normal`. Después, la tarea `cerrar_parte` debe ejecutarse aunque una
de las ramas quede en `skipped`, siempre que no haya fallos y al menos una rama
haya terminado bien.

Cambia la `trigger_rule` de `cerrar_parte` y enlaza las ramas correctamente.

Ejecuta:
    uv run python 03-dags/practicas/practica_2.py
"""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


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

    # TODO: asigna la trigger_rule adecuada para continuar tras una rama omitida
    @task
    def cerrar_parte():
        print("Parte cerrado")

    ruta = decidir()
    urgente = reposicion_urgente()
    normal = reposicion_normal()
    cierre = cerrar_parte()

    ruta >> [urgente, normal]
    # TODO: enlaza urgente y normal hacia cierre


revision_stock()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["revision_stock"]
    cierre = d.get_task("cerrar_parte")
    assert cierre.upstream_task_ids == {"reposicion_urgente", "reposicion_normal"}, (
        "cerrar_parte debe depender de ambas ramas."
    )
    regla = getattr(cierre.trigger_rule, "value", str(cierre.trigger_rule))
    assert regla == "none_failed_min_one_success", (
        f"trigger_rule inesperada: {cierre.trigger_rule}. Usa none_failed_min_one_success."
    )
    print("OK: rama y regla de disparo configuradas.")
