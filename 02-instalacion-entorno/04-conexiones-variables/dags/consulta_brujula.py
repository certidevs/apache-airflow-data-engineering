"""Consulta la base de la tienda con la conexión brujula."""
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def consulta_brujula():
    @task
    def crear_tabla_ventas():
        hook = PostgresHook(postgres_conn_id="brujula")
        hook.run(
            """
            CREATE TABLE IF NOT EXISTS ventas (
                pedido_id integer PRIMARY KEY,
                dia date,
                canal text,
                estado text,
                importe numeric(10,2)
            )
            """
        )

    @task
    def contar_ventas():
        hook = PostgresHook(postgres_conn_id="brujula")
        [(n,)] = hook.get_records("SELECT count(*) FROM ventas")
        print(f"Filas en ventas: {n}")

    crear_tabla_ventas() >> contar_ventas()


consulta_brujula()
