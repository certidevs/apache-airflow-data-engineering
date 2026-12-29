import pendulum
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.sdk import dag

def operador_sql(**kwargs):
    return SQLExecuteQueryOperator(conn_id="brujula", **kwargs)


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"), tags=["prueba"])
def prueba_sql():
    insertar_malicioso = operador_sql(
        task_id="insertar_malicioso", sql="sql/insertar_malicioso.sql",
        parameters={"pedido_id": 99999, "dia": "2025-03-10", "canal": "App'; --", "estado": "Entregado", "importe": "10.00"},
    )
    consultar_malicioso = operador_sql(
        task_id="consultar_malicioso", sql="sql/consultar_malicioso.sql",
        parameters={"pedido_id": 99999},
    )
    dos_sentencias = operador_sql(task_id="dos_sentencias", sql="sql/dos_sentencias.sql")
    insertar_malicioso >> consultar_malicioso
    dos_sentencias

prueba_sql()
