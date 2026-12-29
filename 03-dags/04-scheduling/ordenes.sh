#!/usr/bin/env bash
# Scheduling en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/04-scheduling
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Dos DAG con la misma hora ===

docker compose exec scheduler airflow dags unpause hora_texto
docker compose exec scheduler airflow dags unpause hora_intervalo

cat trabajo/hora_texto.txt

cat trabajo/hora_intervalo.txt
