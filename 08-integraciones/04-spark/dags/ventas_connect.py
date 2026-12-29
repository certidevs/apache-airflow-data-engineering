"""Suma las ventas por mes con Spark Connect, desde una tarea de Python."""
import pendulum

from airflow.sdk import dag, task

from scripts.ventas_por_mes import calcular


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def ventas_connect():
    @task.pyspark(conn_id="spark_connect")
    def ventas_por_mes(spark):
        calcular(spark, 2025, "/opt/airflow/trabajo/connect/ventas-2025")

    ventas_por_mes()


ventas_connect()
