#!/usr/bin/env bash
# Pasar un DAG de Airflow 2 a Airflow 3: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 10-cicd-testing/04-migrar-2-a-3
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Preparar el entorno ===

VER=3.4.1
URL=https://raw.githubusercontent.com/apache/airflow
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python "apache-airflow[postgres]==$VER" ruff \
  --constraint "$URL/constraints-$VER/constraints-3.13.txt"

# === Paso 1: revisar las reglas de Airflow ===

.venv/bin/ruff check dags/parte_diario.py --select AIR30,AIR31

# === Paso 2: importar todos los DAG ===

.venv/bin/ruff check dags/pasa_ruff_falla_import.py --select AIR30,AIR31
.venv/bin/python -c '
from airflow.dag_processing.dagbag import DagBag
b = DagBag(dag_folder="dags")
for k, v in b.import_errors.items():
    print(k.split("/")[-1], "->", v.strip().splitlines()[-1])
'

# === El DAG ya migrado a Airflow 3 ===

export AIRFLOW_HOME="$PWD/.airflow_test"
export AIRFLOW__CORE__DAGS_FOLDER="$PWD/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=false
export AIRFLOW__DATABASE__SQL_ALCHEMY_CONN="sqlite:////$PWD/.airflow_test/airflow.db"
mkdir -p "$AIRFLOW_HOME"
.venv/bin/airflow db migrate
.venv/bin/python -c '
import pendulum
from airflow.dag_processing.dagbag import DagBag
dag = DagBag(dag_folder="dags").dags["ventas_heredado"]
run = dag.test(logical_date=pendulum.datetime(2025, 3, 10, 6, tz="Europe/Madrid"))
print("ESTADO:", run.state)
'
