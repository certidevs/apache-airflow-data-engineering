#!/usr/bin/env bash
# Dynamic Task Mapping en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 04-xcom-taskflow/04-dynamic-task-mapping
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Una copia por fichero ===

docker compose exec scheduler airflow dags unpause canales_marzo
docker compose exec scheduler airflow dags trigger canales_marzo

# === Una copia rota no para las demás ===

mkdir -p trabajo/canales
cp datos/canales/*.csv trabajo/canales/
cp datos/rotos/tienda.csv trabajo/canales/tienda.csv

docker compose exec scheduler airflow dags unpause canales_rompe
docker compose exec scheduler airflow dags trigger canales_rompe
docker compose exec -T postgres psql -U airflow -d airflow -c "
SELECT task_id, rendered_map_index, state
FROM task_instance
WHERE dag_id = 'canales_rompe'
ORDER BY start_date;
"

cp datos/canales/tienda.csv trabajo/canales/tienda.csv
docker compose exec scheduler airflow tasks clear canales_rompe -f -d -y
