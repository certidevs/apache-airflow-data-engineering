#!/usr/bin/env bash
# TaskFlow API en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 04-xcom-taskflow/01-taskflow-api
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El entorno de Brújula ===

docker compose up -d --wait

# === Llamar a una tarea no la ejecuta ===

docker compose exec scheduler python dags/prueba_llamada.py

# === El DAG del parte ===

docker compose exec scheduler airflow dags unpause parte_10_marzo
docker compose exec scheduler airflow dags trigger parte_10_marzo

# === Una tarea @task y un operador ===

cat trabajo/parte.txt

# === El fallo: devolver un objeto propio ===

docker compose exec scheduler airflow tasks test fallo_objeto hacer 2025-03-01
