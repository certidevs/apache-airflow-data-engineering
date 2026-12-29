from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def pedidos_en_base():
    @task
    def conectar():
        gancho = PostgresHook(postgres_conn_id="brujula")
        usuario, base = gancho.get_first("SELECT current_user, current_database()")
        print(f"Conectado como {usuario} a la base {base}")

    conectar()


pedidos_en_base()
