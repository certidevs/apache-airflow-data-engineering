#!/usr/bin/env bash
# Concepto de DAG en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 01-fundamentos/03-dags-concepto
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un DAG con el orden a la vista ===

docker compose up -d --wait

# === Un ciclo no es un DAG ===

docker compose exec scheduler airflow dags list-import-errors
