#!/usr/bin/env bash
# Tuning y rendimiento en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/07-rendimiento
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose up -d --wait

# === Cuatro DAG iguales con límites distintos ===

sleep 30
docker compose exec scheduler airflow pools set ventas 3 "Conexiones a la base de la tienda"
docker compose exec scheduler airflow dags unpause veinte_tareas
docker compose exec scheduler airflow dags unpause veinte_de_cuatro_en_cuatro
docker compose exec scheduler airflow dags unpause veinte_en_fila
docker compose exec scheduler airflow dags unpause veinte_con_pool
docker compose exec scheduler airflow dags trigger veinte_tareas
sleep 60
bash medir.sh veinte_tareas

# === Los cuatro límites, de fuera adentro ===

docker compose up -d --wait
docker compose exec scheduler airflow dags trigger veinte_tareas
sleep 50
bash medir.sh veinte_tareas
rm compose.override.yaml
docker compose up -d --wait

# === max_active_tasks: el DAG se limita a sí mismo ===

docker compose exec scheduler airflow dags trigger veinte_de_cuatro_en_cuatro
sleep 75
bash medir.sh veinte_de_cuatro_en_cuatro

# === max_active_runs: la segunda ejecución espera ===

docker compose exec scheduler airflow dags trigger veinte_en_fila
docker compose exec scheduler airflow dags trigger veinte_en_fila
sleep 15
bash medir.sh veinte_en_fila
sleep 75
bash medir.sh veinte_en_fila

# === Pool: proteger un recurso escaso ===

docker compose exec scheduler airflow dags trigger veinte_con_pool
sleep 100
docker compose exec scheduler airflow pools list -o plain
bash medir.sh veinte_con_pool

# === Leer un fichero también cuesta ===

sleep 30
docker compose exec scheduler airflow dags report -o plain

# === Tu turno ===

sleep 30
docker compose exec scheduler airflow dags unpause veinte_de_diez_en_diez
docker compose exec scheduler airflow dags trigger veinte_de_diez_en_diez
sleep 75
bash medir.sh veinte_de_diez_en_diez
