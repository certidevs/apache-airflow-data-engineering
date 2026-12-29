"""El reemplazo del día, lento a propósito para que dos ejecuciones se crucen."""
import time

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

from pedidos_del_dia import filas_del_dia


@dag(schedule=None, tags=["brujula"])
def cargar_a_la_vez():
    @task
    def reemplazar_despacio(dia: str):
        with PostgresHook(postgres_conn_id="brujula").get_conn() as conn:
            conn.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
            time.sleep(20)
            with conn.cursor() as cur:
                cur.executemany(
                    "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)", filas_del_dia(dia))

    reemplazar_despacio("{{ ds }}")


cargar_a_la_vez()
