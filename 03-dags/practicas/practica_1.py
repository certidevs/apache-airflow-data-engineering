"""Práctica 1 (Módulo 3): configura un DAG preparado para producción.

Enunciado:
Completa los parámetros del decorador `@dag` de `envios_diarios` para que:
  - Tenga `start_date` fija el 1 de marzo de 2025 en la zona `Europe/Madrid`.
  - No ejecute días atrasados al activarse (`catchup=False`).
  - Solo admita una ejecución activa a la vez (`max_active_runs=1`).
  - Incluya la etiqueta `"logistica"`.
  - Herede `retries=2` en todas sus tareas mediante `default_args`.

Ejecuta:
    uv run python 03-dags/practicas/practica_1.py
"""

from datetime import datetime

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


# TODO: sustituye datetime.now() por pendulum.datetime con zona Europe/Madrid y añade los parámetros
@dag(
    dag_id="envios_diarios",
    schedule="0 7 * * *",
    start_date=datetime.now(),
)
def envios_diarios():
    @task
    def contar_envios():
        return 12

    contar_envios()


envios_diarios()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["envios_diarios"]
    assert d.start_date is not None and d.start_date.tzinfo is not None, (
        "start_date debe ser una fecha fija con zona horaria."
    )
    local = d.start_date.in_timezone("Europe/Madrid")
    assert (local.year, local.month, local.day) == (2025, 3, 1), (
        f"start_date debe ser el 1 de marzo de 2025 en Europe/Madrid (recibido: {local})."
    )
    assert d.catchup is False, "catchup debe ser False."
    assert d.max_active_runs == 1, "max_active_runs debe ser 1."
    assert "logistica" in d.tags, "Añade la etiqueta 'logistica'."
    assert d.get_task("contar_envios").retries == 2, "Las tareas deben heredar retries=2."
    print("OK: DAG envios_diarios configurado correctamente.")
