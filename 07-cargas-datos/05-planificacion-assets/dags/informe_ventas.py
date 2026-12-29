"""Escribe el informe del último día cargado cuando llega el asset ventas."""
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import Asset, dag, task

SALIDA = Path("/opt/airflow/trabajo/informe.txt")


@dag(schedule=[Asset("ventas")], tags=["brujula"])
def informe_ventas():
    @task
    def escribir_informe():
        [(dia, n, total)] = PostgresHook(postgres_conn_id="brujula").get_records(
            "SELECT dia, count(*), sum(importe) FROM ventas "
            "WHERE dia = (SELECT max(dia) FROM ventas) GROUP BY dia")
        texto = f"Ventas del {dia}: {n} pedidos, {total} euros"
        SALIDA.write_text(texto + "\n", encoding="utf-8")
        print(texto)

    escribir_informe()


informe_ventas()
