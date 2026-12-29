#!/usr/bin/env bash
# Airflow con dbt para transformaciones de datos: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/03-dbt
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === dbt no cabe en la imagen de Airflow ===

docker run --rm --entrypoint python apache/airflow:3.4.1 -m pip install --dry-run \
  --constraint \
  https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.13.txt \
  "dbt-core==1.12.8" 2>&1 | grep -E "Cannot install|depends on|requested \("

# === Un entorno propio para dbt ===

docker compose down -v --remove-orphans
docker compose up -d --build --wait

# === Un BashOperator: todo en una tarea ===

until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q ventas_bash; do sleep 2; done
docker compose exec scheduler airflow dags unpause ventas_bash
docker compose exec scheduler airflow dags trigger --run-id bash-1 ventas_bash >/dev/null
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run -o plain ventas_bash bash-1
docker compose exec scheduler grep -rho 'Done. PASS=[^"]*' \
  /opt/airflow/logs/dag_id=ventas_bash/run_id=bash-1/

perl -pi -e 's/sum\(importe\) as/sum(importe_total) as/' dbt/models/ventas_por_canal.sql
docker compose exec scheduler airflow dags trigger --run-id bash-2 ventas_bash >/dev/null
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run -o plain ventas_bash bash-2
docker compose exec scheduler grep -rhoE \
  "Database Error in model [^ ]+ \([^)]*\)|column .* does not exist" \
  /opt/airflow/logs/dag_id=ventas_bash/ | sed 's/\\"/"/g'

perl -pi -e 's/sum\(importe_total\) as/sum(importe) as/' dbt/models/ventas_por_canal.sql

# === Una tarea por modelo con Cosmos ===

until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q ventas_cosmos; do sleep 2; done
docker compose exec scheduler airflow dags unpause ventas_cosmos
docker compose exec scheduler airflow dags trigger --run-id cosmos-1 \
  ventas_cosmos >/dev/null
sleep 60
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_cosmos cosmos-1

perl -pi -e 's/sum\(importe\) as/sum(importe_total) as/' dbt/models/ventas_por_canal.sql
docker compose exec scheduler airflow dags trigger --run-id cosmos-2 \
  ventas_cosmos >/dev/null
sleep 60
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_cosmos cosmos-2

# === Repite solo el modelo que falla ===

perl -pi -e 's/sum\(importe_total\) as/sum(importe) as/' dbt/models/ventas_por_canal.sql
docker compose exec scheduler airflow tasks clear ventas_cosmos \
  -t 'modelos_dbt.ventas_por_canal' -f -d -y >/dev/null
sleep 25
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_cosmos cosmos-2
docker compose exec scheduler find /opt/airflow/logs/dag_id=ventas_cosmos/run_id=cosmos-2 \
  -name "attempt=*.log"

# === Cosmos lee el DAG al cargarlo ===

docker compose exec scheduler airflow config get-value core dagbag_import_timeout

# === Tu turno ===

perl -pi -e 's/sum\(importe\) as/sum(importe_total) as/' dbt/models/ventas_por_dia.sql
docker compose exec scheduler airflow dags trigger --run-id cosmos-3 \
  ventas_cosmos >/dev/null
sleep 60
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_cosmos cosmos-3

perl -pi -e 's/sum\(importe_total\) as/sum(importe) as/' dbt/models/ventas_por_dia.sql
docker compose exec scheduler airflow tasks clear ventas_cosmos \
  -t 'modelos_dbt.ventas_por_dia' -f -d -y >/dev/null
sleep 25
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_cosmos cosmos-3
