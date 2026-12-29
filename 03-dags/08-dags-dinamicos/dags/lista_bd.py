from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

NOMBRES = PostgresHook("brujula").get_records(
    "VALUES ('pedidos.csv'), ('lineas_pedido.csv'), ('productos.csv')"
)


@dag(schedule=None, tags=["brujula", "medir"])
def lista_de_la_bd():
    @task
    def mostrar():
        print(NOMBRES)

    mostrar()


lista_de_la_bd()
