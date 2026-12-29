#!/usr/bin/env bash
# La API de Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/08-api-publica
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un usuario solo para el programa ===

docker compose up -d --wait
sleep 30
docker compose exec scheduler airflow dags unpause carga_dia

# === El programa que lo lanza ===

python3 lanzar_carga.py automatizacion brujula-programa tienda

# === Tres errores habituales ===

TOKEN=$(curl -s -X POST http://localhost:8080/auth/token -H 'Content-Type: application/json' \
  -d '{"username": "automatizacion", "password": "brujula-programa"}' \
  | python3 -c 'import json, sys; print(json.load(sys.stdin)["access_token"])')
curl -s -w ' %{http_code}\n' -u automatizacion:brujula-programa http://localhost:8080/api/v2/dags
curl -s -w ' %{http_code}\n' -H "Authorization: Bearer $TOKEN" http://localhost:8080/api/v2/dags/carga_mes
curl -s -w ' %{http_code}\n' -X POST http://localhost:8080/api/v2/dags/carga_dia/dagRuns \
  -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' -d '{"conf": {"canal": "app"}}'

# === Desde la terminal con airflowctl ===

export AIRFLOW_CLI_TOKEN=$(uvx --from apache-airflow-ctl airflowctl auth token --username automatizacion --password brujula-programa)
uvx --from apache-airflow-ctl airflowctl dags trigger carga_dia --conf '{"canal": "app"}' --dag-run-id desde_terminal > /dev/null
sleep 15
uvx --from apache-airflow-ctl airflowctl dagrun get carga_dia desde_terminal --output yaml | grep state

# === Tu turno ===

docker compose up -d --wait
python3 lanzar_carga.py automatizacion brujula-programa
