"""Una copia de contar_canal por cada fichero de datos/canales/."""
import csv
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

CARPETA = Path("/opt/airflow/datos/canales")


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def canales_marzo():
    @task
    def listar_canales() -> list[str]:
        return sorted(p.name for p in CARPETA.glob("*.csv"))

    @task(map_index_template="{{ task.op_kwargs['fichero'] }}", max_active_tis_per_dag=2)
    def contar_canal(fichero: str, mes: str) -> dict:
        with (CARPETA / fichero).open(encoding="utf-8") as f:
            lector = csv.DictReader(f)
            primera = next(lector)
            if "pedido_id" not in primera:
                raise ValueError(f"{fichero} no tiene la columna pedido_id")
            pedidos = 1 + sum(1 for _ in lector)
        print(f"{mes} / {fichero}: {pedidos} pedidos")
        return {"mes": mes, "fichero": fichero, "pedidos": pedidos}

    @task
    def total_marzo(resultados: list[dict]) -> int:
        total = sum(r["pedidos"] for r in resultados)
        print(f"Total de marzo: {total}")
        return total

    total_marzo(contar_canal.partial(mes="2025-03").expand(fichero=listar_canales()))


canales_marzo()
