#!/usr/bin/env bash
# Primer DAG en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 01-fundamentos/02-primer-dag
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === ¿Cómo escribo mi primer DAG? ===

docker compose up -d --wait

# === Lánzalo en pausa y mira qué pasa ===

docker compose exec scheduler airflow dags trigger mi_primer_dag

# === Cuando el DAG no aparece ===

docker compose exec scheduler airflow dags list --columns dag_id,is_paused
docker compose exec scheduler airflow dags list-import-errors
