import time

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def parte_largo():
    @task
    def cargar(n: int) -> int:
        time.sleep(60)
        return n

    for i in range(4):
        cargar.override(task_id=f"carga_{i}")(i)


parte_largo()
