import csv
import time
from pathlib import Path

from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos")
RECUENTO = Path("/opt/airflow/trabajo/recuento.txt")


def leer(nombre: str) -> int:
    time.sleep(3)
    with (DATOS / nombre).open(encoding="utf-8") as fichero:
        return sum(1 for _ in csv.DictReader(fichero))


@dag(schedule=None, tags=["brujula", "dependencias"])
def dependencias():
    @task
    def pedidos():
        return leer("pedidos.csv")

    @task
    def lineas():
        return leer("lineas_pedido.csv")

    @task
    def productos():
        return leer("productos.csv")

    @task
    def unir(n_pedidos: int, n_lineas: int, n_productos: int):
        RECUENTO.write_text(
            f"pedidos={n_pedidos}\nlineas={n_lineas}\nproductos={n_productos}\n",
            encoding="utf-8",
        )

    n_pedidos = pedidos()
    n_lineas = lineas()
    n_productos = productos()
    unir(n_pedidos, n_lineas, n_productos)


dependencias()
