#!/usr/bin/env bash
# Tipos de Executor en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/01-executors
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose up -d --wait

# === Doce tareas dentro del scheduler ===

docker compose exec scheduler airflow dags unpause parte_concurrente
docker compose exec scheduler airflow dags trigger parte_concurrente

docker compose top scheduler | grep -E 'PID|worker'

# === Con dos huecos, las demás esperan ===

docker compose -f compose.yaml -f override.yaml up -d --wait --force-recreate scheduler
docker compose exec scheduler airflow dags trigger parte_concurrente --run-id cola
docker compose exec scheduler airflow tasks states-for-dag-run parte_concurrente cola -o plain | grep canal_ | sort -k3

# === Qué pasa si se reinicia el scheduler ===

docker compose up -d --wait --force-recreate scheduler
docker compose exec scheduler airflow dags unpause parte_largo
docker compose exec scheduler airflow dags trigger parte_largo --run-id corte
sleep 15
docker compose exec scheduler airflow tasks states-for-dag-run parte_largo corte -o plain | grep carga_
docker compose restart scheduler
sleep 30
docker compose top scheduler | grep -E 'PID|worker'
docker compose exec scheduler airflow tasks states-for-dag-run parte_largo corte -o plain | grep carga_

docker compose logs scheduler | grep -A4 "Reset the following"
docker compose exec scheduler sh -c 'ls /opt/airflow/logs/dag_id=parte_largo/run_id=corte/task_id=carga_0'

# === Varios executors a la vez ===

docker compose exec scheduler airflow dags list-import-errors
