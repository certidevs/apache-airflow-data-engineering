from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "ramas"])
def trampa():
    @task
    def falla():
        raise ValueError("el fichero no trae la columna canal")

    @task(trigger_rule="all_done")
    def siempre():
        print("registro cerrado")

    falla() >> siempre()


trampa()
