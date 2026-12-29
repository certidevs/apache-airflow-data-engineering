#!/usr/bin/env bash
# Monitorización de Apache Airflow con Prometheus y Grafana: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/05-monitorizacion
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose up -d --wait

# === Preguntar desde fuera ===

curl -s http://localhost:8080/api/v2/monitor/health | python3 -m json.tool

python3 vigilar.py 5 10 > vigilar.log 2>&1 &
sleep 5
docker compose kill scheduler
sleep 50
cat vigilar.log
docker compose start scheduler

# === Provocar una cola y un fallo ===

docker compose up -d --wait
sleep 30
curl -s http://localhost:9102/metrics | grep '^airflow_scheduler_heartbeat'
sleep 20
curl -s http://localhost:9102/metrics | grep '^airflow_scheduler_heartbeat'

docker compose exec scheduler airflow dags unpause parte_concurrente
docker compose exec scheduler airflow dags unpause parte_falla
docker compose exec scheduler airflow dags trigger parte_concurrente
docker compose exec scheduler airflow dags trigger parte_falla
sleep 30
curl -s http://localhost:9102/metrics | grep -E '^airflow_(executor_queued_tasks|executor_running_tasks|pool_scheduled_slots|ti_failures) '
