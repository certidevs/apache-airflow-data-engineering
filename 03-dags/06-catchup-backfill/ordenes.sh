#!/usr/bin/env bash
# Catchup, backfill y reruns en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/06-catchup-backfill
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === catchup: que Airflow las cree al activar el DAG ===

docker compose exec scheduler airflow dags unpause ventas_con_catchup
docker compose exec scheduler airflow dags unpause ventas_sin_catchup

# === backfill: pedir tú el rango ===

docker compose exec scheduler airflow backfill create --dag-id ventas_sin_catchup \
    --from-date 2025-03-03 --to-date 2025-03-09 --dry-run | grep '^| 2025'

docker compose exec scheduler airflow backfill create --dag-id ventas_sin_catchup \
    --from-date 2025-03-03 --to-date 2025-03-09T23:00:00+01:00 --dry-run | grep '^| 2025'

docker compose exec scheduler airflow backfill create --dag-id ventas_sin_catchup \
    --from-date 2025-03-03 --to-date 2025-03-09T23:00:00+01:00 --max-active-runs 2

# === Rehacer lo que ya existe ===

docker compose exec scheduler airflow tasks clear ventas_sin_catchup -t cargar \
    -s 2025-03-07T23:00:00+01:00 -e 2025-03-07T23:00:00+01:00 -y
