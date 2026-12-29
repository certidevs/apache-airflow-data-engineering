import csv
from collections import Counter
from datetime import timedelta
from pathlib import Path

import pendulum
from airflow.sdk import dag, task

DATOS = Path("/opt/airflow/datos/pedidos.csv")
TRABAJO = Path("/opt/airflow/trabajo")


@dag(
    schedule="0 6 * * *",
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    max_active_runs=1,
    default_args={"owner": "ventas", "retries": 2, "retry_delay": timedelta(minutes=1)},
    tags=["brujula", "pedidos"],
)
def pedidos_dia():
    @task
    def contar(ds: str) -> dict[str, int]:
        with DATOS.open(encoding="utf-8") as fichero:
            pedidos = csv.DictReader(fichero)
            return dict(Counter(p["canal"] for p in pedidos if p["fecha"].startswith(ds)))

    @task
    def escribir(canales: dict[str, int], ds: str):
        lineas = [f"Pedidos del {ds}"]
        lineas += [f"{canal}: {n}" for canal, n in sorted(canales.items())]
        lineas.append(f"Total: {sum(canales.values())}")
        (TRABAJO / f"resumen-{ds}.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    escribir(contar())


pedidos_dia()
