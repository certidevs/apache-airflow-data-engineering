"""Solución de la práctica 1 (Módulo 4)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="salidas_multiples", schedule=None, tags=["practica"])
def salidas_multiples():
    @task(multiple_outputs=True)
    def resumen_canal() -> dict[str, str | int]:
        return {"pedidos": 9, "importe": "801.76"}

    @task
    def guardar_totales(pedidos: int, importe: str):
        print(f"Pedidos: {pedidos}, importe: {importe}")

    datos = resumen_canal()
    guardar_totales(pedidos=datos["pedidos"], importe=datos["importe"])


salidas_multiples()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["salidas_multiples"]
    assert d.get_task("resumen_canal").multiple_outputs is True
    assert "guardar_totales" in d.get_task("resumen_canal").downstream_task_ids
    print("OK: salidas múltiples conectadas correctamente.")
