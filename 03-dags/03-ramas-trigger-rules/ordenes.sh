#!/usr/bin/env bash
# Ramas y reglas de disparo: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/03-ramas-trigger-rules
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Una tarea que elige el camino ===

docker compose exec scheduler airflow dags unpause ramas
docker compose exec scheduler airflow dags trigger ramas --logical-date 2025-03-10
docker compose exec scheduler airflow dags trigger ramas --logical-date 2026-01-01

# === El fallo: la tarea que une las ramas se salta ===

docker compose exec scheduler airflow dags trigger ramas --logical-date 2025-03-11

# === Cuatro reglas que cubren casi todo ===

docker compose exec scheduler airflow dags unpause trampa
docker compose exec scheduler airflow dags trigger trampa

# === @task.short_circuit: no seguir ===

docker compose exec scheduler airflow dags unpause corte
docker compose exec scheduler airflow dags trigger corte
