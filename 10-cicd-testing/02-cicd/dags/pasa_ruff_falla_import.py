# Ejemplo intencional de fallo: ruff no detecta que SQLExecuteQueryOperatr no existe,
# pero DagBag sí lo atrapa al importar la carpeta.
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperatr
from airflow.sdk import dag


@dag(schedule=None)
def pasa_ruff_falla_import():
    SQLExecuteQueryOperatr(task_id="crear", conn_id="brujula", sql="SELECT 1")


pasa_ruff_falla_import()
