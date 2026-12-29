import pendulum
from airflow.sdk import dag, task


@dag(
    dag_id="parte_versionado",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula"],
)
def parte_versionado():
    @task
    def extraer():
        print("Version 1: extrayendo pedidos")
        return 9

    @task
    def revisar(n: int):
        print(f"Version 1: revisando {n} pedidos")
        return n

    @task
    def publicar(n: int):
        print(f"Version 1: publicando {n} pedidos")

    publicar(revisar(extraer()))


parte_versionado()
