"""Práctica 2 (Módulo 10): corrige un DAG heredado hasta que pase ruff y DagBag.

Enunciado:
La cadena `CODIGO_DAG` contiene dos problemas de migración:
  - Usa `schedule_interval` en lugar de `schedule`.
  - Importa `SQLExecuteQueryOperatr` (error tipográfico que `ruff` no ve pero
    `DagBag` sí atrapa).

Corrígelo hasta que pasen tanto `ruff check --select AIR30,AIR31` como `DagBag`.

Ejecuta:
    uv run python 10-cicd-testing/practicas/practica_2.py
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from airflow.dag_processing.dagbag import DagBag

# TODO: cambia SQLExecuteQueryOperatr por SQLExecuteQueryOperator y schedule_interval por schedule
CODIGO_DAG = """
import pendulum
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperatr
from airflow.sdk import dag

@dag(
    dag_id="ventas_migrado",
    schedule_interval="0 6 * * *",
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
)
def ventas_migrado():
    SQLExecuteQueryOperatr(task_id="consultar", conn_id="brujula", sql="SELECT 1")

ventas_migrado()
"""


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        fichero = Path(td) / "ventas_migrado.py"
        fichero.write_text(CODIGO_DAG, encoding="utf-8")
        ruff = subprocess.run(
            [sys.executable, "-m", "ruff", "check", str(fichero), "--select", "AIR30,AIR31"],
            capture_output=True,
            text=True,
        )
        assert ruff.returncode == 0, f"ruff encontró avisos:\n{ruff.stdout}\n{ruff.stderr}"
        bag = DagBag(dag_folder=str(td))
        assert not bag.import_errors, f"DagBag encontró errores: {bag.import_errors}"
        assert "ventas_migrado" in bag.dags
    print("OK: DAG migrado pasa ruff AIR30/AIR31 y DagBag.")
