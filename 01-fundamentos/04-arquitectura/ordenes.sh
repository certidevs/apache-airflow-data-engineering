#!/usr/bin/env bash
# Arquitectura de Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 01-fundamentos/04-arquitectura
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === ¿Quién lee el fichero, quién decide y quién ejecuta? ===

docker compose up -d --wait

curl -s http://localhost:8080/api/v2/monitor/health

# === El DAG Processor lee los ficheros ===

docker compose stop dag-processor

ls dags
docker compose exec scheduler airflow dags list --columns dag_id

docker compose start dag-processor

# === El Scheduler decide qué puede empezar ===

docker compose stop scheduler

docker compose start scheduler

# === El Executor ejecuta las tareas ===

docker compose exec scheduler cat /etc/hostname
