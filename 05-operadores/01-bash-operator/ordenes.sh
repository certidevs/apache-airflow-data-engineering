#!/usr/bin/env bash
# BashOperator en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 05-operadores/01-bash-operator
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El entorno de Brújula ===

docker compose up -d --wait

# === Lanzar el día 10 de marzo ===

docker compose exec scheduler airflow dags unpause parte_bash
docker compose exec scheduler airflow dags trigger parte_bash -l 2025-03-10

# === Cuando el fallo sale en verde ===

docker compose exec -T scheduler bash -c 'cat /opt/airflow/datos/no-existe.csv | wc -l; echo "código de salida: $?"'
docker compose exec -T scheduler bash -c 'set -o pipefail; cat /opt/airflow/datos/no-existe.csv | wc -l; echo "código de salida: $?"'

docker compose exec -T scheduler airflow tasks test parte_sin_espacio sin_espacio 2025-03-10 2>&1 | grep TemplateNotFound

# === El código de salida decide ===

docker compose exec -T scheduler airflow tasks test prueba_99 sale_99 2025-03-10 2>&1 | grep -E "return code|Skipping"
docker compose exec -T scheduler airflow tasks test prueba_99 sale_1 2025-03-10 2>&1 | grep -E "return code|Task failed"
