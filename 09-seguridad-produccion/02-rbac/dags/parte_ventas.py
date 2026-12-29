from airflow.sdk import dag, task


@dag(
    schedule=None,
    tags=["brujula"],
    access_control={
        "Ventas": {"DAGs": {"can_read", "can_edit"}, "DAG Runs": {"can_read", "can_create"}},
    },
)
def parte_ventas():
    @task
    def contar():
        print("Parte de ventas")

    contar()


parte_ventas()
