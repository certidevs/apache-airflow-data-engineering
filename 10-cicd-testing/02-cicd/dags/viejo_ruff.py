# Ejemplo intencional para probar ruff con F401: task se importa pero no se usa.
from airflow.sdk import dag, task


@dag(schedule=None)
def viejo_ruff():
    return None


viejo_ruff()
