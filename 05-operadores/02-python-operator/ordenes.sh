#!/usr/bin/env bash
# PythonOperator en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 05-operadores/02-python-operator
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El entorno de Brújula ===

docker compose up -d --wait

docker compose exec -T scheduler python3 -c "import pandas; print(pandas.__version__)"

docker compose exec -T scheduler sh -c 'python3 -m venv /opt/airflow/trabajo/pandas2 && /opt/airflow/trabajo/pandas2/bin/pip install -q pandas==2.2.3'

# === Las tres versiones, una por tarea ===

docker compose exec -T scheduler airflow dags trigger parte_python -l 2025-03-10

docker compose exec -T scheduler airflow tasks test parte_python version_externa 2025-03-10 2>&1 | grep "Returned value"

# === Lo que no viaja al otro entorno ===

docker compose exec -T scheduler airflow tasks test prueba_aislado con_contexto 2025-03-10 2>&1 | grep -E '^con_contexto\(\) missing 1 required positional argument'
