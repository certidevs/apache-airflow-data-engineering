"""Práctica 3 (Módulo 4): mapeo dinámico por canal con .partial().expand().

Enunciado:
La tarea `listar_canales` devuelve la lista de ficheros a procesar. Completa el
DAG para que `procesar_canal` se mapee dinámicamente sobre esa lista fijando
`dia="2025-03-10"` con `.partial(...)`.

Ejecuta:
    uv run python 04-xcom-taskflow/practicas/practica_3.py
"""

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
    # TODO: usa procesar_canal.partial(dia="2025-03-10").expand(fichero=canales)
    resumir([procesar_canal(fichero="app.csv", dia="2025-03-10")])


mapeo_canales()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors, f"Errores al importar: {bag.import_errors}"
    d = bag.dags["mapeo_canales"]
    tarea = d.get_task("procesar_canal")
    assert getattr(tarea, "is_mapped", False) is True, (
        "procesar_canal debe ser una tarea mapeada dinámicamente con .expand()."
    )
    assert "resumir" in tarea.downstream_task_ids, (
        "resumir debe ir después de procesar_canal."
    )
    print("OK: tarea mapeada dinámicamente con .partial().expand().")
