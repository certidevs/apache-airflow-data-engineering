#!/usr/bin/env bash
# Encontrar el fallo de un DAG: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 02-instalacion-entorno/05-depurar-dag
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === No aparece: el fichero no se puede leer ===

docker compose exec scheduler airflow dags list-import-errors -o plain

docker compose exec scheduler airflow dags reserialize

# === Aparece y falla: el error está en la tarea ===

docker compose exec scheduler airflow dags unpause falla
docker compose exec scheduler airflow dags trigger falla

docker compose exec scheduler airflow dags pause falla
docker compose exec scheduler airflow tasks test falla leer_marzo 2025-03-10 \
  2>&1 | grep '^FileNotFoundError'

# === Depurar el DAG entero con dag.test() ===

docker compose exec scheduler python dags/fecha_con_zona.py \
  2>&1 | grep -oE 'starting task_id=[a-z_]+|hola.*|DagRun Finished'

# === Dos trampas con las fechas ===

docker compose exec scheduler python dags/fecha_con_zona.py 2>&1 | grep '^ValueError'

for d in 2025-02-01 2025-03-10; do
  echo "== $d"
  docker compose exec scheduler airflow dags test fecha_con_zona $d 2>&1 |
    grep -oE 'starting task_id=[a-z_]+| state=[a-z]+'
done

# === Tu turno ===

docker compose exec scheduler airflow tasks test falla leer_marzo 2025-03-10 \
  2>&1 | grep -oE 'Returned value was: [a-z_,]+'
docker compose exec scheduler airflow dags unpause falla
docker compose exec scheduler airflow dags trigger falla
sleep 20
docker compose exec scheduler airflow dags list-runs falla
