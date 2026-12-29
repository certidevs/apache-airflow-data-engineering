"""expand_kwargs: cada diccionario de la lista es una copia distinta."""
import csv
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

CARPETA = Path("/opt/airflow/datos/canales")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def canales_kwargs():
    @task
    def listar() -> list[dict]:
        return [
            {"fichero": nombre, "mes": "2025-03"}
            for nombre in sorted(p.name for p in CARPETA.glob("*.csv"))
        ]

    @task
    def contar(fichero: str, mes: str) -> dict:
        with (CARPETA / fichero).open(encoding="utf-8") as f:
            pedidos = sum(1 for _ in csv.DictReader(f))
        return {
            "fichero": fichero,
            "mes": mes,
            "pedidos": pedidos,
        }

    @task
    def total(resultados: list[dict]) -> int:
        print(f"Total: {sum(r['pedidos'] for r in resultados)}")
        return sum(r["pedidos"] for r in resultados)

    total(contar.expand_kwargs(listar()))


canales_kwargs()
