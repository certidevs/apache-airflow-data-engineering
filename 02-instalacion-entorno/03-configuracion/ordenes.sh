#!/usr/bin/env bash
# Configuración de Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 02-instalacion-entorno/03-configuracion
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El fichero no siempre manda ===

docker compose exec scheduler \
  grep -E "^(parallelism|refresh_interval) =" airflow.cfg
docker compose exec scheduler airflow config get-value core parallelism
docker compose exec scheduler airflow config get-value dag_processor refresh_interval

# === Quién gana ===

docker compose exec scheduler \
  sed -i 's/^default_timezone = utc$/default_timezone = Europe\/Madrid/' airflow.cfg
docker compose exec scheduler airflow config get-value core default_timezone
docker compose exec -e AIRFLOW__CORE__DEFAULT_TIMEZONE=utc scheduler \
  airflow config get-value core default_timezone

docker compose up -d --wait --force-recreate scheduler

# === Un guion de menos no da error ===

docker compose exec -e AIRFLOW__CORE_PARALLELISM=99 scheduler \
  airflow config get-value core parallelism
docker compose exec -e AIRFLOW__CORE__PARALLELISM=99 scheduler \
  airflow config get-value core parallelism

# === Cuánto tarda en aparecer un DAG ===

sed 's/parte_diario/nuevo_15/g' dags/parte_diario.py > dags/nuevo_15.py
inicio=$(date +%s)
until docker compose exec -T scheduler airflow dags list 2>/dev/null | grep -q nuevo_15
do sleep 2; done
echo "nuevo_15 ha aparecido a los $(( $(date +%s) - inicio )) s"

docker compose -f compose.yaml -f override-refresh.yaml \
  up -d --wait --force-recreate dag-processor
sleep 60
sed 's/parte_diario/nuevo_300/g' dags/parte_diario.py > dags/nuevo_300.py
inicio=$(date +%s)
until docker compose exec -T scheduler airflow dags list 2>/dev/null | grep -q nuevo_300
do sleep 2; done
echo "nuevo_300 ha aparecido a los $(( $(date +%s) - inicio )) s"

docker compose up -d --wait --force-recreate dag-processor
rm dags/nuevo_15.py dags/nuevo_300.py

# === La hora de la caja ===

sleep 30
docker compose exec scheduler airflow dags details cierre_caja -o plain | grep run_after
docker compose -f compose.yaml -f override-zona.yaml \
  up -d --wait --force-recreate dag-processor
sleep 40
docker compose exec scheduler airflow dags details cierre_caja -o plain | grep run_after

docker compose up -d --wait --force-recreate dag-processor

# === Tu turno ===

docker compose exec scheduler airflow config get-value core parallelism
docker compose up -d --wait
docker compose exec scheduler airflow config get-value core parallelism
