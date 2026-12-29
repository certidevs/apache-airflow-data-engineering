#!/usr/bin/env bash
# TaskFlow avanzado con TaskGroups y múltiples salidas en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 04-xcom-taskflow/03-taskflow-avanzado
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un TaskGroup por canal ===

docker compose exec scheduler airflow dags unpause por_canal
docker compose exec scheduler airflow dags trigger por_canal

# === Romper el trabajo a propósito ===

docker compose exec scheduler airflow dags unpause limpieza_rompe
docker compose exec scheduler airflow dags trigger limpieza_rompe
docker compose exec -T postgres psql -U airflow -d airflow -c "
SELECT task_id, state
FROM task_instance
WHERE dag_id = 'limpieza_rompe'
ORDER BY start_date;
"

docker compose exec -T postgres psql -U brujula -d brujula -c "\dt"
