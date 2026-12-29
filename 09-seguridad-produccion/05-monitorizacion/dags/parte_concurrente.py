import time

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def parte_concurrente():
    @task
    def revisar_canal(numero: int):
        time.sleep(20)

    revisar_canal.expand(numero=list(range(1, 13)))


parte_concurrente()
