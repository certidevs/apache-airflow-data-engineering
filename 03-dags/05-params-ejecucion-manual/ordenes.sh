#!/usr/bin/env bash
# Lanzar un DAG a mano con parámetros: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/05-params-ejecucion-manual
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El fallo: lanzarlo sin fecha ===

docker compose exec scheduler airflow dags unpause con_ds
docker compose exec scheduler airflow dags trigger con_ds

# === Arreglo 1: decir la fecha al lanzar ===

docker compose exec scheduler airflow dags trigger con_ds --logical-date 2025-03-10

# === Arreglo 2: preguntar el día con Param ===

docker compose exec scheduler airflow dags unpause con_param
docker compose exec scheduler airflow dags trigger con_param --conf '{"canal": "App"}'

docker compose exec scheduler airflow dags trigger con_param \
  --conf '{"canal": "Radio"}' 2>&1 | grep ParamValidationError:

# === Arreglo 3: usar el momento del lanzamiento ===

docker compose exec scheduler airflow dags unpause con_hoy
docker compose exec scheduler airflow dags trigger con_hoy

# === Lanzar dos veces el mismo día ===

docker compose exec scheduler airflow tasks clear con_ds -s 2025-03-10 -e 2025-03-10 -y
