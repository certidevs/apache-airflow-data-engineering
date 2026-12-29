#!/usr/bin/env bash
# Testing de DAGs en Apache Airflow con pytest: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 10-cicd-testing/01-testing-dags
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Prepara el entorno de pruebas ===

VER=3.4.1
URL=https://raw.githubusercontent.com/apache/airflow
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python "apache-airflow[postgres]==$VER" \
  --constraint "$URL/constraints-$VER/constraints-3.13.txt" pytest

# === Nivel 4: PostgreSQL y dag.test() ===

export AIRFLOW_HOME=/tmp/airflow_test
export AIRFLOW__CORE__LOAD_EXAMPLES=false
export AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=sqlite:////tmp/airflow_test/airflow.db
.venv/bin/pytest -v --tb=short

# === Recorrer el DAG entero con dag.test() ===

export AIRFLOW__CORE__DAGS_FOLDER="$PWD/dags"
export AIRFLOW_HOME=/tmp/airflow_test
mkdir -p "$AIRFLOW_HOME"
export AIRFLOW__CORE__LOAD_EXAMPLES=false
export AIRFLOW__DATABASE__SQL_ALCHEMY_CONN="sqlite:///$AIRFLOW_HOME/airflow.db"
.venv/bin/airflow db migrate
AIRFLOW_CONN_BRUJULA=postgresql://brujula:cumbre_local@127.0.0.1:5432/brujula \
BRUJULA_DATOS="$PWD/datos" \
.venv/bin/python -c '
import pendulum
from airflow.dag_processing.dagbag import DagBag
dag = DagBag(dag_folder="dags").dags["carga_ventas"]
run = dag.test(logical_date=pendulum.datetime(2025, 3, 10, 6, tz="Europe/Madrid"))
print("ESTADO:", run.state)
'
