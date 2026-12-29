"""Práctica 1 (Módulo 4): salidas múltiples y tipo serializable en XCom.

Enunciado:
La tarea `resumen_canal` calcula dos métricas (total de pedidos e importe en
texto para no perder precisión ni fallar en JSON). Activa `multiple_outputs=True`
en `resumen_canal` y pasa cada salida por separado a `guardar_totales`.

Ejecuta:
    uv run python 04-xcom-taskflow/practicas/practica_1.py
"""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="salidas_multiples", schedule=None, tags=["practica"])
def salidas_multiples():
    # TODO: activa multiple_outputs=True en el decorador
    @task
    def resumen_canal() -> dict[str, str | int]:
        return {"pedidos": 9, "importe": "801.76"}

    @task
    def guardar_totales(pedidos: int, importe: str):
        print(f"Pedidos: {pedidos}, importe: {importe}")

    datos = resumen_canal()
    # TODO: pasa datos["pedidos"] y datos["importe"] a guardar_totales
    guardar_totales(0, "0.00")


salidas_multiples()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["salidas_multiples"]
    assert d.get_task("resumen_canal").multiple_outputs is True, (
        "Activa multiple_outputs=True en resumen_canal."
    )
    assert "guardar_totales" in d.get_task("resumen_canal").downstream_task_ids, (
        "guardar_totales debe recibir las salidas de resumen_canal."
    )
    print("OK: salidas múltiples conectadas correctamente.")
