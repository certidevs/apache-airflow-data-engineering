"""Suma las ventas por mes en el clúster Spark, con SparkSubmitOperator."""
import pendulum

from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from airflow.sdk import dag


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def ventas_spark():
    SparkSubmitOperator(
        task_id="ventas_por_mes",
        conn_id="spark_default",
        application="/opt/airflow/dags/scripts/ventas_por_mes.py",
        application_args=[
            "--anio", "2025",
            "--salida", "/opt/airflow/trabajo/spark/ventas-2025",
            "--pausa", "0",
        ],
        conf={
            "spark.executor.memory": "1g",
            "spark.executor.cores": "1",
            "spark.hadoop.fs.permissions.umask-mode": "000",
        },
    )


ventas_spark()
