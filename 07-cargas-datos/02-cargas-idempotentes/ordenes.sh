#!/usr/bin/env bash
# Cargas que se pueden repetir: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/02-cargas-idempotentes
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Insertar dos veces ===

docker compose exec scheduler airflow tasks test cargar_idempotente \
  crear_tablas 2025-03-10 >/dev/null 2>&1
docker compose exec scheduler airflow tasks test cargar_idempotente \
  insertar 2025-03-10 >/dev/null 2>&1
docker compose exec scheduler airflow tasks test cargar_idempotente \
  insertar 2025-03-10 >/dev/null 2>&1
docker compose exec postgres psql -U brujula -c \
  "SELECT canal, count(*), sum(importe) FROM ventas GROUP BY canal ORDER BY canal;"

docker compose exec postgres psql -U brujula -c \
  "SELECT pedido_id, count(*) FROM ventas
   GROUP BY pedido_id HAVING count(*) > 1 ORDER BY pedido_id;"

# === Borrar el día e insertar, en una transacción ===

docker compose exec postgres psql -U brujula -c 'TRUNCATE ventas;'
docker compose exec scheduler airflow tasks test cargar_idempotente \
  reemplazar_dia 2025-03-10 >/dev/null 2>&1
docker compose exec scheduler airflow tasks test cargar_idempotente \
  reemplazar_dia 2025-03-10 >/dev/null 2>&1
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas;"

docker compose exec scheduler airflow tasks test cargar_idempotente \
  reemplazar_en_dos_pasos 2025-03-10 2>&1 | grep '^RuntimeError'
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas;"

# === Clave primaria y ON CONFLICT ===

docker compose exec scheduler airflow tasks test cargar_idempotente \
  cargar_con_clave 2025-03-10 >/dev/null 2>&1
docker compose exec scheduler airflow tasks test cargar_idempotente \
  cargar_con_clave 2025-03-10 >/dev/null 2>&1
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas_clave;"

docker compose exec scheduler airflow tasks test cargar_idempotente \
  cargar_con_clave_sin_uno 2025-03-10 >/dev/null 2>&1
docker compose exec postgres psql -U brujula -c \
  "SELECT * FROM ventas_clave WHERE pedido_id = 53400;"

# === Dos ejecuciones a la vez ===

docker compose exec postgres psql -U brujula -c 'TRUNCATE ventas;'
docker compose exec scheduler airflow dags unpause cargar_a_la_vez
for hora in 06 07; do
  docker compose exec scheduler airflow dags trigger cargar_a_la_vez \
    --logical-date "2025-03-10 $hora:00:00+01:00" >/dev/null
done
sleep 60
docker compose exec postgres psql -U brujula -c \
  "SELECT count(*), sum(importe) FROM ventas;"
