from pathlib import Path

from airflow.sdk import dag, task

FALLOS = Path("/opt/airflow/trabajo/fallos.txt")


def apuntar(linea):
    with FALLOS.open("a", encoding="utf-8") as fichero:
        fichero.write(linea + "\n")


def aviso_de_tarea(context):
    apuntar(f"Tarea: {context['task_instance'].task_id}")


def aviso_de_ejecucion(context):
    apuntar(f"Ejecución: {context['dag'].dag_id}")


@dag(schedule=None, tags=["brujula"], on_failure_callback=aviso_de_ejecucion)
def parte_tres_canales():
    @task(on_failure_callback=aviso_de_tarea)
    def cargar(canal: str):
        raise ValueError(f"No hay pedidos de {canal}")

    for canal in ["web", "app", "tienda"]:
        cargar.override(task_id=f"cargar_{canal}")(canal)


parte_tres_canales()
