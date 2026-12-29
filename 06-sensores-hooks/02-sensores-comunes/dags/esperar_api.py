from airflow.providers.http.sensors.http import HttpSensor
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "sensores"])
def esperar_api():
    esperar = HttpSensor(
        task_id="esperar_api_server",
        http_conn_id="api_brujula",
        endpoint="/api/v2/version",
        response_check=lambda respuesta: respuesta.json()["version"].startswith("3."),
        poke_interval=10,
        timeout=120,
        mode="reschedule",
    )

    @task
    def decir_listo():
        print("El servidor contesta")

    esperar >> decir_listo()


esperar_api()
