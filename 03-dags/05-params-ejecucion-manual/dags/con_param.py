import csv
from pathlib import Path

from airflow.sdk import Param, dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")


@dag(
    schedule=None,
    params={
        "dia": Param("2025-03-10", type="string", format="date"),
        "canal": Param("Web", enum=["Web", "App", "Tienda"]),
    },
    tags=["brujula", "params"],
)
def con_param():
    @task
    def parte(params: dict):
        dia, canal = params["dia"], params["canal"]
        with DATOS.open(encoding="utf-8") as fichero:
            pedidos = csv.DictReader(fichero)
            n = sum(p["fecha"].startswith(dia) and p["canal"] == canal for p in pedidos)
        texto = f"{dia} {canal}: {n} pedidos"
        Path("/opt/airflow/trabajo/parte.txt").write_text(texto + "\n")
        print(texto)

    parte()


con_param()
