"""Solución de la práctica 1 (Módulo 10)."""

import pendulum
from airflow.sdk import dag, task


def comprobar_politica(d) -> list[str]:
    errores: list[str] = []
    if not d.tags:
        errores.append(f"{d.dag_id}: faltan tags")
    if any((t.retries or 0) < 1 for t in d.tasks):
        errores.append(f"{d.dag_id}: hay tareas sin reintentos")
    if d.schedule is not None and d.start_date is None:
        errores.append(f"{d.dag_id}: falta start_date")
    return errores


if __name__ == "__main__":
    @dag(
        dag_id="dag_correcto",
        schedule="0 6 * * *",
        start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
        tags=["brujula"],
        default_args={"retries": 1},
    )
    def dag_correcto():
        @task
        def tarea():
            return 1
        tarea()

    @dag(dag_id="dag_malo", schedule="0 6 * * *")
    def dag_malo():
        @task
        def sin_reintentos():
            return 1
        sin_reintentos()

    assert comprobar_politica(dag_correcto()) == []
    assert len(comprobar_politica(dag_malo())) == 3
    print("OK: función de política de calidad de DAG lista para CI.")
