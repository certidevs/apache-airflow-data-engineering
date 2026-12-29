import time
from datetime import timedelta

from airflow.sdk import dag, task


@dag(schedule=None, dagrun_timeout=timedelta(seconds=40), tags=["brujula", "reintentos"])
def colgada():
    @task(execution_timeout=timedelta(seconds=10))
    def consulta_con_limite():
        time.sleep(300)

    @task
    def consulta_sin_limite():
        time.sleep(300)

    consulta_con_limite()
    consulta_sin_limite()


colgada()
