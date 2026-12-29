"""La misma idea, pero sobre trabajo/canales/, donde tienda.csv está roto."""
import csv
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

CARPETA = Path("/opt/airflow/trabajo/canales")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def canales_rompe():
    @task
    def listar_canales() -> list[str]:
        return sorted(p.name for p in CARPETA.glob("*.csv"))

    @task(map_index_template="{{ task.op_kwargs['fichero'] }}")
    def contar_canal(fichero: str) -> dict:
        with (CARPETA / fichero).open(encoding="utf-8") as f:
            lector = csv.DictReader(f)
            primera = next(lector)
            if "pedido_id" not in primera:
                raise ValueError(f"{fichero} no tiene la columna pedido_id")
            pedidos = 1 + sum(1 for _ in lector)
        print(f"{fichero}: {pedidos} pedidos")
        return {"fichero": fichero, "pedidos": pedidos}

    @task
    def total_marzo(resultados: list[dict]) -> int:
        total = sum(r["pedidos"] for r in resultados)
        print(f"Total de marzo: {total}")
        return total

    total_marzo(contar_canal.expand(fichero=listar_canales()))


canales_rompe()
