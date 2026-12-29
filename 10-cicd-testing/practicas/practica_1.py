"""Práctica 1 (Módulo 10): valida una carpeta de DAG con una prueba de política.

Enunciado:
Completa `comprobar_politica(dag)` para devolver una lista de mensajes de error
si un DAG incumple alguna de estas reglas:
  - No tiene etiquetas (`tags`).
  - Alguna tarea tiene `retries < 1`.
  - Tiene planificación (`schedule is not None`) pero no `start_date`.

Ejecuta:
    uv run python 10-cicd-testing/practicas/practica_1.py
"""

import pendulum
from airflow.sdk import dag, task


def comprobar_politica(d) -> list[str]:
    errores: list[str] = []
    # TODO: implementa las tres comprobaciones y añade cada problema a errores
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

    assert comprobar_politica(dag_correcto()) == [], "El DAG correcto no debe tener errores."
    hallazgos = comprobar_politica(dag_malo())
    assert len(hallazgos) == 3, (
        f"Se esperaban 3 errores en dag_malo (tags, retries, start_date), salieron {len(hallazgos)}: {hallazgos}"
    )
    print("OK: función de política de calidad de DAG lista para CI.")
