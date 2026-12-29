"""Cuenta los pedidos de marzo en el disco y en un almacén S3, con el mismo código."""
import pendulum

from airflow.sdk import ObjectStoragePath, dag, task

DISCO = "file:///opt/airflow/datos/canales/"
NUBE = "s3://aws_default@ventas/marzo/"


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def almacenamiento_cloud():
    @task
    def contar_pedidos(carpeta: str) -> dict[str, int]:
        cuentas = {}
        for fichero in sorted(ObjectStoragePath(carpeta).iterdir()):
            texto = fichero.read_text(encoding="utf-8")
            cuentas[fichero.name] = len(texto.splitlines()) - 1
        return cuentas

    @task
    def crear_cubo():
        ObjectStoragePath("s3://aws_default@ventas/").mkdir(exist_ok=True)

    @task
    def copiar_a_nube():
        for origen in ObjectStoragePath(DISCO).iterdir():
            origen.copy(ObjectStoragePath(NUBE) / origen.name)

    cubo = crear_cubo()
    subida = copiar_a_nube()
    cubo >> subida
    contar_pedidos(DISCO)
    subida >> contar_pedidos(NUBE)


almacenamiento_cloud()
