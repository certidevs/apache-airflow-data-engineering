"""Tareas que comparten los DAG de esta lección."""
import csv
from pathlib import Path

from airflow.sdk import task


@task
def contar_fichero(ruta: str) -> int:
    with Path(ruta).open(encoding="utf-8") as f:
        return sum(1 for _ in csv.DictReader(f))
