from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "params"])
def con_hoy():
    @task
    def dia(dag_run):
        fecha = dag_run.logical_date or dag_run.run_after
        print(f"{fecha:%Y-%m-%d}")

    dia()


con_hoy()
