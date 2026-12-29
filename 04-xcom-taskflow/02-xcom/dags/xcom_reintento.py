"""Airflow borra los XCom del intento fallido antes de reintentar."""
from datetime import timedelta

import pendulum
from airflow.sdk import dag, task

@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def xcom_reintento():
    @task(retries=1, retry_delay=timedelta(seconds=5))
    def intento(**context):
        ti = context["ti"]
        if ti.try_number == 1:
            ti.xcom_push(key="intento", value="primero")
            raise RuntimeError("Fallo a propósito en el primer intento")
        ti.xcom_push(key="intento", value="segundo")
        return "ok"

    intento()


xcom_reintento()
