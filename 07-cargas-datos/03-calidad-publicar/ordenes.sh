#!/usr/bin/env bash
# Comprobar los datos antes de publicar: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/03-calidad-publicar
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Cargar sin revisar, en verde ===

docker compose exec scheduler airflow dags unpause cargar_sin_revisar
docker compose exec scheduler airflow dags trigger cargar_sin_revisar \
  --run-id sin_revisar --logical-date '2025-03-10 06:00:00+01:00' >/dev/null
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  cargar_sin_revisar sin_revisar -o plain 2>/dev/null \
  | awk '{printf "%-20s %s\n", $3, $4}'
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*) AS filas, count(DISTINCT pedido_id) AS pedidos,
   count(*) - count(canal) AS sin_canal, sum(importe) FROM ventas;"

# === Revisar antes de publicar ===

docker compose exec postgres psql -U brujula -c 'TRUNCATE ventas;'
docker compose exec scheduler airflow dags unpause cargar_con_revision
docker compose exec scheduler airflow dags trigger cargar_con_revision \
  --run-id roto --logical-date '2025-03-10 06:00:00+01:00' >/dev/null
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run \
  cargar_con_revision roto -o plain 2>/dev/null \
  | awk '{printf "%-20s %s\n", $3, $4}'
docker compose exec postgres psql -U brujula -c "SELECT count(*) FROM ventas;"

# === Leer qué ha fallado ===

docker compose exec scheduler airflow tasks test cargar_con_revision \
  revisar_columnas 2025-03-10 2>&1 | grep -A 9 '^The following tests'

# === Un día bueno y un día vacío ===

docker compose exec scheduler airflow dags trigger cargar_con_revision \
  --run-id bueno --logical-date '2025-03-11 06:00:00+01:00' >/dev/null
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run \
  cargar_con_revision bueno -o plain 2>/dev/null \
  | awk '{printf "%-20s %s\n", $3, $4}'
docker compose exec scheduler airflow tasks test cargar_con_revision \
  avisar_pedido_caro 2025-03-11 2>&1 | grep -o 'Pedido de[^[]*'
docker compose exec postgres psql -U brujula -c \
  "SELECT dia, count(*), sum(importe) FROM ventas GROUP BY dia;"

docker compose exec scheduler airflow dags trigger cargar_con_revision \
  --run-id vacio --logical-date '2026-01-01 06:00:00+01:00' >/dev/null
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run \
  cargar_con_revision vacio -o plain 2>/dev/null \
  | awk '{printf "%-20s %s\n", $3, $4}'
