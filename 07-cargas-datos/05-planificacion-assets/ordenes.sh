#!/usr/bin/env bash
# Planificar por datos con assets: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/05-planificacion-assets
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El informe a las siete, vacío ===

docker compose exec postgres psql -U brujula -c \
  "CREATE TABLE IF NOT EXISTS ventas (pedido_id integer, dia date,
   canal text, estado text, importe numeric(10, 2));"

docker compose exec scheduler airflow tasks test informe_hora \
  leer_dia 2025-03-10 2>&1 | grep 'pedidos'

# === Avisar cuando el dato está ===

docker compose exec scheduler airflow dags unpause cargar_ventas
docker compose exec scheduler airflow dags unpause informe_ventas
docker compose exec scheduler airflow dags trigger cargar_ventas \
  --logical-date '2025-03-10 06:00:00+01:00'
sleep 30
docker compose exec scheduler cat /opt/airflow/trabajo/informe.txt

# === Una revisión en rojo no lanza el informe ===

docker compose exec scheduler airflow dags trigger cargar_ventas \
  --run-id sin_pedidos --logical-date '2026-01-01 06:00:00+01:00'
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  cargar_ventas sin_pedidos -o plain | awk 'NR>1 {print $3, $4}' | sort
docker compose exec scheduler airflow dags list-runs informe_ventas \
  -o plain | grep -c asset_triggered

# === Tres avisos, tres informes ===

for dia in 11 12 13; do
  docker compose exec scheduler airflow dags trigger cargar_ventas \
    --logical-date "2025-03-${dia} 06:00:00+01:00"
done
sleep 60
docker compose exec scheduler airflow dags list-runs informe_ventas \
  -o plain | grep -c asset_triggered
