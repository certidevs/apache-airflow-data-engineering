from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def parte_falla():
    @task
    def leer_tienda():
        raise ValueError("La tienda no responde")

    leer_tienda()


parte_falla()
