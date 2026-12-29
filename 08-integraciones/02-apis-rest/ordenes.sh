#!/usr/bin/env bash
# Airflow con APIs REST usando SimpleHttpOperator y HttpHook: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/02-apis-rest
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Una API de prueba con límite ===

docker compose up -d --wait

# === La clave va en la conexión ===

docker compose exec scheduler airflow connections add api_productos \
  --conn-type http --conn-host api-mock --conn-port 8000 \
  --conn-extra '{"Authorization": "Bearer clave-de-prueba"}'

# === Un catálogo por páginas ===

docker compose exec scheduler airflow dags test catalogo_api 2>&1 \
  | grep -oE "Productos en .*|Returned value was: [0-9]+"

# === Dos llamadas a la vez, y la tercera recibe un 429 ===

# Espera a que Airflow lea el DAG nuevo, y después lo activa
until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q rafaga_sin_pool; do sleep 2; done
docker compose exec scheduler airflow dags unpause rafaga_sin_pool
docker compose exec scheduler airflow dags trigger --run-id sin-pool-1 rafaga_sin_pool
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain rafaga_sin_pool sin-pool-1

docker compose exec scheduler grep -rhoE "429 Client Error[^\"]*" \
  /opt/airflow/logs/dag_id=rafaga_sin_pool/ | head -n 1

# === Un pool con dos plazas ===

docker compose exec scheduler airflow pools set api-productos 2 "Llamadas a la API a la vez"
docker compose exec scheduler airflow dags unpause rafaga_con_pool
docker compose exec scheduler airflow dags trigger \
  --run-id con-pool-1 rafaga_con_pool >/dev/null
sleep 4
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain rafaga_con_pool con-pool-1

# === Un 404 no se reintenta, un 500 sí ===

# Espera a que Airflow lea el DAG nuevo, y después lo lanza
until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q errores_api; do sleep 2; done
docker compose exec scheduler airflow dags unpause errores_api
docker compose exec scheduler airflow dags trigger --run-id errores-1 errores_api
sleep 45
docker compose exec scheduler sh -c \
  'cd /opt/airflow/logs/dag_id=errores_api/run_id=errores-1 && ls -R'

# === Tu turno ===

docker compose exec scheduler airflow pools set api-productos 1 "Llamadas a la API a la vez"
docker compose exec scheduler airflow dags trigger \
  --run-id una-plaza-1 rafaga_con_pool >/dev/null
sleep 4
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain rafaga_con_pool una-plaza-1
