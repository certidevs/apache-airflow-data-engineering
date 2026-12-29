#!/usr/bin/env bash
# Pedir la aprobación de una persona: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 07-cargas-datos/06-aprobacion-humana
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Preguntar solo cuando hace falta ===

docker compose exec postgres psql -U brujula -c \
  "CREATE TABLE IF NOT EXISTS ventas (pedido_id integer, dia date,
   canal text, estado text, importe numeric(10, 2));"

docker compose exec scheduler airflow tasks test publicar_con_aprobacion \
  cargar 2025-03-09 >/dev/null 2>&1
docker compose exec scheduler airflow dags unpause publicar_con_aprobacion
docker compose exec scheduler airflow dags trigger publicar_con_aprobacion \
  --run-id marzo10 --logical-date '2025-03-10 06:00:00+01:00'
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  publicar_con_aprobacion marzo10 -o plain | awk 'NR>1 {print $3, $4}' | sort

# === Contestar desde la interfaz ===

docker compose exec scheduler airflow tasks test publicar_con_aprobacion \
  cargar 2025-03-12 >/dev/null 2>&1
docker compose exec scheduler airflow dags trigger publicar_con_aprobacion \
  --run-id marzo13 --logical-date '2025-03-13 06:00:00+01:00'

for dia in marzo10 marzo13; do
  echo $dia
  docker compose exec -T scheduler airflow tasks states-for-dag-run \
    publicar_con_aprobacion $dia -o plain | awk '$3 ~ /aprob/ {print "  " $3, $4}'
done
docker compose exec scheduler cat /opt/airflow/trabajo/publicado.txt

# === Cuando nadie contesta ===

docker compose exec scheduler airflow dags unpause publicar_timeout
docker compose exec scheduler airflow dags trigger publicar_timeout \
  --run-id plazo --logical-date '2025-03-20 06:00:00+01:00'
sleep 60
docker compose exec scheduler airflow tasks states-for-dag-run \
  publicar_timeout plazo -o plain | awk 'NR>1 {print $3, $4}' | sort

# === Un día normal no pregunta ===

docker compose exec scheduler airflow dags trigger publicar_con_aprobacion \
  --run-id marzo14 --logical-date '2025-03-14 06:00:00+01:00'
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  publicar_con_aprobacion marzo14 -o plain | awk 'NR>1 {print $3, $4}' | sort
docker compose exec scheduler cat /opt/airflow/trabajo/publicado.txt
