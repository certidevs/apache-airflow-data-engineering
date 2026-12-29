#!/usr/bin/env bash
# Definición de DAGs en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/01-dag-definicion
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Lánzalo para un día concreto ===

docker compose exec scheduler airflow dags unpause pedidos_dia
docker compose exec scheduler airflow dags trigger pedidos_dia --logical-date 2025-03-10

cat trabajo/resumen-2025-03-10.txt

# === El fallo: datetime.now() como fecha de inicio ===

docker compose exec scheduler airflow dags unpause con_now
for i in 1 2 3; do
  docker compose exec scheduler airflow dags trigger con_now
  sleep 40
done
