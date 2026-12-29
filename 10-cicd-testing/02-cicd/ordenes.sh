#!/usr/bin/env bash
# CI/CD para Apache Airflow con GitHub Actions: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 10-cicd-testing/02-cicd
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Qué detecta Ruff antes de importar los DAG ===

.venv/bin/ruff check dags/viejo_ruff.py --select AIR30,AIR31,F401

.venv/bin/ruff check dags/viejo_ruff.py --select AIR30,AIR31,F401 --fix

# === El peligro: pasar ruff y fallar al importar ===

.venv/bin/ruff check dags/pasa_ruff_falla_import.py --select AIR30,AIR31
.venv/bin/python -c '
from airflow.dag_processing.dagbag import DagBag
b = DagBag(dag_folder="dags")
for k, v in b.import_errors.items():
    print(k.split("/")[-1], "->", v.strip().splitlines()[-1])
'

# === Publicar solo en verde y volver atrás ===

# Estas dos van en tu propio repositorio de GitHub, el que publica tus DAG.
# No las ejecutes en la carpeta del curso: desharían su último cambio.
git revert HEAD
git push origin main
