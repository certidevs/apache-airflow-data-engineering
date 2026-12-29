#!/usr/bin/env bash
# Reintentos y tiempos máximos: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/07-reintentos-timeouts
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Reintentos con espera creciente ===

docker compose exec scheduler airflow dags unpause reintentos
docker compose exec scheduler airflow dags trigger reintentos

# === Tiempos máximos ===

docker compose exec scheduler airflow dags unpause colgada
docker compose exec scheduler airflow dags trigger colgada

# === Elegir qué errores se reintentan ===

docker compose exec scheduler airflow dags unpause reintentos_politica
docker compose exec scheduler airflow dags trigger reintentos_politica
