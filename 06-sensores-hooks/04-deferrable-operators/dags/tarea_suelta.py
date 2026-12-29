from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "deferrable"])
def tarea_suelta():
    @task
    def saludar():
        print("Hay sitio libre")

    saludar()


tarea_suelta()
