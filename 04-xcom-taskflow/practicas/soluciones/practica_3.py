"""Solución de la práctica 3 (Módulo 4)."""

from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(dag_id="mapeo_canales", schedule=None, tags=["practica"])
def mapeo_canales():
    @task
    def listar_canales() -> list[str]:
        return ["app.csv", "tienda.csv", "web.csv"]

    @task
    def procesar_canal(fichero: str, dia: str) -> str:
        return f"{dia}:{fichero}"

    @task
    def resumir(resultados: list[str]):
        print(resultados)

    canales = listar_canales()
    procesados = procesar_canal.partial(dia="2025-03-10").expand(fichero=canales)
    resumir(procesados)


mapeo_canales()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["mapeo_canales"]
    tarea = d.get_task("procesar_canal")
    assert getattr(tarea, "is_mapped", False) is True
    assert "resumir" in tarea.downstream_task_ids
    print("OK: tarea mapeada dinámicamente con .partial().expand().")
