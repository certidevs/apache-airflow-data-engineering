#!/usr/bin/env bash
# XCom en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 04-xcom-taskflow/02-xcom
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Lo que devolvió una tarea, en la interfaz ===

docker compose exec scheduler airflow dags unpause xcom_ruta
docker compose exec scheduler airflow dags trigger xcom_ruta

# === Lo mismo en la base de metadatos ===

docker compose exec -T postgres psql -U airflow -d airflow -c "
SELECT ti.dag_id, ti.task_id, x.key, octet_length(x.value::text) AS bytes
FROM xcom_v2 x
JOIN task_instance ti ON ti.id = x.task_instance_id
WHERE ti.dag_id = 'xcom_ruta'
ORDER BY ti.task_id, x.key;
"

docker compose exec scheduler airflow dags unpause xcom_pedidos
docker compose exec scheduler airflow dags trigger xcom_pedidos
docker compose exec -T postgres psql -U airflow -d airflow -c "
SELECT ti.task_id, octet_length(x.value::text) AS bytes
FROM xcom_v2 x
JOIN task_instance ti ON ti.id = x.task_instance_id
WHERE ti.task_id IN ('leer_todos', 'guardar_ruta')
  AND x.key = 'return_value'
ORDER BY bytes DESC;
"

# === xcom_pull a mano, y el fallo sin task_ids ===

docker compose exec scheduler airflow tasks test xcom_pull usar_sin_id 2025-03-01

# === Lo que se borra al reintentar ===

docker compose exec scheduler airflow dags unpause xcom_reintento
docker compose exec scheduler airflow dags trigger xcom_reintento
docker compose exec -T postgres psql -U airflow -d airflow -c "
SELECT x.key, x.value, ti.try_number, ti.state
FROM xcom_v2 x
JOIN task_instance ti ON ti.id = x.task_instance_id
WHERE ti.dag_id = 'xcom_reintento'
ORDER BY ti.try_number;
"
