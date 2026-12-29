#!/usr/bin/env bash
# Introducción a Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 01-fundamentos/01-introduccion
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Arranca el proyecto ===

echo "AIRFLOW_UID=$(id -u)" > .env

docker compose up -d --wait

# === Lanza el parte ===

cat trabajo/parte.txt

# === Quita el fichero y vuelve a lanzarlo ===

mv datos/pedidos.csv datos/pedidos.csv.apartado

# === Repite la ejecución cuando hayas arreglado la causa ===

mv datos/pedidos.csv.apartado datos/pedidos.csv
