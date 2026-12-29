"""Espera a que el fichero de la web llegue al almacén y lo cuenta."""
import pendulum

from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from airflow.sdk import ObjectStoragePath, dag, task


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def espera_pedidos_web():
    esperar = S3KeySensor(
        task_id="esperar_web",
        aws_conn_id="aws_default",
        bucket_name="ventas",
        bucket_key="marzo/web.csv",
        deferrable=True,
        poke_interval=10,
        timeout=300,
    )

    @task
    def contar_web() -> int:
        ruta = "s3://aws_default@ventas/marzo/web.csv"
        texto = ObjectStoragePath(ruta).read_text(encoding="utf-8")
        return len(texto.splitlines()) - 1

    esperar >> contar_web()


espera_pedidos_web()
