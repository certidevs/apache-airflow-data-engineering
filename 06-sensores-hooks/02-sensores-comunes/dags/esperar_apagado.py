from datetime import timedelta

from airflow.providers.http.sensors.http import HttpSensor
from airflow.sdk import dag


@dag(schedule=None, tags=["brujula", "sensores"])
def esperar_apagado():
    for nombre, reintentos in [("sin_reintentos", 0), ("con_reintentos", 10)]:
        HttpSensor(
            task_id=nombre,
            http_conn_id="api_apagada",
            endpoint="/api/v2/version",
            retries=reintentos,
            retry_delay=timedelta(seconds=30),
            poke_interval=10,
            timeout=120,
            mode="reschedule",
        )


esperar_apagado()
