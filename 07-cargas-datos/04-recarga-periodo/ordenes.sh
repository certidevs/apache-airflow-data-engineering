#!/usr/bin/env bash
# Rehacer un periodo ya cargado: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/04-recarga-periodo
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un DAG con la regla equivocada ===

docker compose exec postgres psql -U brujula -c \
  "CREATE TABLE IF NOT EXISTS ventas (pedido_id integer, dia date,
   canal text, estado text, importe numeric(10, 2));"

# === Contar los días antes de crearlos ===

docker compose exec scheduler airflow backfill create \
  --dag-id ventas_dia \
  --from-date '2025-03-01 06:00:00+01:00' \
  --to-date '2025-03-31 06:00:00+02:00' --dry-run 2>/dev/null \
  | awk '/^\| 2025/ {n++; f=$2" "$3} END {print "última:", f; print n, "ejecuciones"}'
docker compose exec scheduler airflow backfill create \
  --dag-id ventas_dia \
  --from-date 2025-03-01 --to-date 2025-03-31 --dry-run 2>/dev/null \
  | awk '/^\| 2025/ {n++; f=$2" "$3} END {print "última:", f; print n, "ejecuciones"}'

# === Cargar marzo con la regla vieja ===

docker compose exec scheduler airflow dags unpause ventas_dia
docker compose exec scheduler airflow backfill create \
  --dag-id ventas_dia \
  --from-date '2025-03-01 06:00:00+01:00' \
  --to-date '2025-03-31 06:00:00+02:00' --max-active-runs 4 >/dev/null 2>&1

while docker compose exec -T scheduler airflow dags list-runs ventas_dia \
  -o plain 2>/dev/null | grep -qE ' (queued|running) '; do sleep 5; done
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas
   WHERE dia BETWEEN '2025-03-01' AND '2025-03-31';"

# === Corregir la regla y no rehacer nada ===

RANGO="--from-date 2025-03-01T06:00:00+01:00 \
  --to-date 2025-03-31T06:00:00+02:00"
for modo in none completed; do
  docker compose exec scheduler sh -c "airflow backfill create --dag-id ventas_dia \
    $RANGO --reprocess-behavior $modo --dry-run 2>/dev/null" \
    | awk '/^\| 2025/ {n++} END {print n+0, "ejecuciones"}'
done
docker compose exec scheduler sh -c \
  "airflow backfill create --dag-id ventas_dia $RANGO" \
  >/dev/null 2>&1
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas
   WHERE dia BETWEEN '2025-03-01' AND '2025-03-31';"

# === Rehacer marzo con completed ===

sleep 30
docker compose exec scheduler sh -c "airflow backfill create --dag-id ventas_dia \
  $RANGO --reprocess-behavior completed --max-active-runs 4 --run-backwards" 2>&1 \
  | grep 'AlreadyRunningBackfill:'
while docker compose exec -T scheduler airflow dags list-runs ventas_dia \
  -o plain 2>/dev/null | grep -qE ' (queued|running) '; do sleep 5; done
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas
   WHERE dia BETWEEN '2025-03-01' AND '2025-03-31';"
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas
   WHERE estado = 'Cancelado' AND dia BETWEEN '2025-03-01' AND '2025-03-31';"
