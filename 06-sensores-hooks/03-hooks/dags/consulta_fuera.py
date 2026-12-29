from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

hook = PostgresHook(postgres_conn_id="brujula")
PEDIDOS = hook.get_first("SELECT COUNT(*) FROM ventas")[0]


@dag(schedule=None, tags=["brujula", "hooks"])
def consulta_fuera():
    @task
    def decir():
        print(PEDIDOS)

    decir()


consulta_fuera()
