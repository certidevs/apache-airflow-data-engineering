#!/usr/bin/env bash
# Airflow en Docker Compose: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 02-instalacion-entorno/01-docker-compose
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El ZIP de Brújula ===

echo "AIRFLOW_UID=$(id -u)" > .env

docker compose up -d --wait

# === Cómo sabes que están listos ===

docker compose ps --format 'table {{.Service}}\t{{.Status}}'
docker compose exec scheduler python -c "import json, urllib.request as r
d = json.load(r.urlopen('http://api-server:8080/api/v2/monitor/health'))
for pieza, datos in d.items():
    print(pieza, datos['status'])"

# === Un DAG que ya viene hecho ===

docker compose exec scheduler airflow dags unpause parte_diario
docker compose exec scheduler airflow dags trigger parte_diario

cat trabajo/parte.txt

# === Parar sin borrar, o borrar del todo ===

docker compose down
docker compose up -d --wait
docker compose exec scheduler airflow dags list-runs parte_diario -o plain | cut -c1-64
docker compose down -v
docker compose up -d --wait
docker compose exec scheduler airflow dags list-runs parte_diario -o plain | cut -c1-64

# === Un secreto distinto en el scheduler ===

docker compose -f compose.yaml -f override-jwt.yaml up -d --wait --force-recreate scheduler
docker compose exec scheduler airflow dags unpause parte_diario
docker compose exec scheduler airflow dags trigger parte_diario
sleep 30
docker compose logs scheduler --since 60s | grep "Invalid auth token"
docker compose exec scheduler airflow dags list-runs parte_diario -o plain | cut -c1-64

docker compose up -d --wait --force-recreate scheduler

# === Tu turno ===

docker compose stop triggerer
docker compose exec scheduler airflow dags trigger parte_diario
sleep 40
docker compose ps -a --format 'table {{.Service}}\t{{.Status}}'
docker compose exec scheduler airflow dags list-runs parte_diario -o plain | cut -c1-64
