#!/usr/bin/env bash
# Providers cloud en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 05-operadores/04-providers-cloud
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El entorno de Brújula ===

docker compose up -d --wait

# === Qué trae ya la imagen ===

docker compose exec scheduler airflow providers list

docker compose exec -T scheduler python3 -c "from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator"

# === Añadir el proveedor de Spark ===

docker run --rm --entrypoint python3 brujula-airflow-providers -c "import airflow; print(airflow.__version__)"
docker run --rm --entrypoint python3 brujula-airflow-providers -c "from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator; print('SparkSubmitOperator OK')"

docker run --rm --entrypoint python3 brujula-airflow-providers -m pip check
