#!/usr/bin/env bash
# Airflow con bases de datos relacionales: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/01-bases-datos
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El día, en dos tareas ===

docker compose exec scheduler airflow dags unpause cargar_dia
docker compose exec scheduler airflow dags trigger cargar_dia \
  --logical-date '2025-03-10 06:00:00+01:00'
sleep 30
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas;"

docker compose exec postgres psql -U brujula -c \
  "SELECT * FROM ventas ORDER BY pedido_id;"

# === Dos años, de tres formas ===

docker compose exec scheduler airflow tasks test cargar_todos medir 2025-03-10 \
  2>&1 | grep -oE '(Fila a fila|insert_rows|COPY): +[0-9]+ filas en [0-9.]+ s'

# === Un precio con coma, a mitad de la carga ===

sed 's/^7101,53396,127,1,42.9,0.0/7101,53396,127,1,"42,9",0.0/' \
  datos/lineas_pedido.csv > trabajo/lineas_rotas.csv
grep '^7101,' trabajo/lineas_rotas.csv

docker compose exec scheduler airflow tasks test cargar_a_medias preparar \
  2025-03-10 >/dev/null 2>&1
docker compose exec scheduler airflow tasks test cargar_a_medias sin_transaccion \
  2025-03-10 2>&1 | grep '^decimal\.'
docker compose exec scheduler airflow tasks test cargar_a_medias en_una_transaccion \
  2025-03-10 2>&1 | grep '^decimal\.'
docker compose exec postgres psql -U brujula -c \
  "SELECT 'sin transacción' AS carga, count(*) AS filas FROM ventas_sin
   UNION ALL SELECT 'con transacción', count(*) FROM ventas_con;"
