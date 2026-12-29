import pendulum
import orjson
from airflow.sdk import dag, task


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["prueba"],
)
def prueba_aislado_roto():
    @task.virtualenv(requirements=["orjson==3.11.5"])
    def lee_json():
        return orjson.dumps({"pedidos": 9})

    lee_json()


prueba_aislado_roto()
