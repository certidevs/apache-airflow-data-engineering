#!/usr/bin/env bash
# Dependencias entre tareas en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/02-dependencias
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Tres lecturas y un recuento ===

docker compose exec scheduler airflow dags unpause dependencias
docker compose exec scheduler airflow dags trigger dependencias

# === El fallo: [a, b] >> [c, d] ===

docker compose exec scheduler airflow dags list-import-errors -o plain
