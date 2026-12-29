import pendulum
from airflow.sdk import dag, task


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"), tags=["prueba"])
def prueba_aislado():
    @task.virtualenv(requirements=["orjson==3.11.5"])
    def lee_json():
        import orjson
        return orjson.dumps({"pedidos": 9})

    @task.virtualenv(requirements=["orjson==3.11.5"])
    def con_contexto(ti):
        return ti.xcom_pull(task_ids="lee_json")

    lee_json() >> con_contexto()


prueba_aislado()
