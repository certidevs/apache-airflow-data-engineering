import time

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def parte_concurrente():
    @task
    def contar_canal(n: int) -> int:
        time.sleep(20)
        return n

    @task
    def sumar(conteos: list[int]) -> int:
        return sum(conteos)

    sumar([contar_canal.override(task_id=f"canal_{i:02d}")(i) for i in range(12)])


parte_concurrente()
