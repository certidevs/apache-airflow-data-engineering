#!/usr/bin/env bash
# Introducción a sensores en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 06-sensores-hooks/01-sensores-introduccion
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Arrancar el entorno ===

docker compose up -d --wait

# === Esperar el fichero con FileSensor ===

sleep 20
docker compose exec scheduler airflow tasks test esperando_fichero esperar_pedidos 2025-03-10 2>&1 | grep "NotFoundException:"

docker compose exec scheduler airflow connections add fs_default --conn-type fs --conn-extra '{"path":"/"}'

docker compose exec scheduler airflow dags unpause esperando_fichero
docker compose exec scheduler airflow dags trigger esperando_fichero --run-id prueba1

sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperando_fichero prueba1 | cut -c1-90
mkdir -p trabajo/entrada
cp datos/pedidos.csv trabajo/entrada/
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run esperando_fichero prueba1 | cut -c1-90
docker compose logs scheduler | grep -o "Pedidos en el fichero: [0-9]*"

# === poke ocupa un sitio y reschedule lo suelta ===

sleep 20
docker compose exec scheduler airflow dags unpause ocho_en_poke
docker compose exec scheduler airflow dags unpause tarea_suelta
docker compose exec scheduler airflow dags trigger ocho_en_poke --run-id prueba1
sleep 20
docker compose exec scheduler airflow dags trigger tarea_suelta --run-id prueba1
sleep 15
docker compose exec scheduler airflow tasks states-for-dag-run ocho_en_poke prueba1 | cut -c1-90
docker compose exec scheduler airflow tasks states-for-dag-run tarea_suelta prueba1 | cut -c1-90

docker compose exec scheduler airflow dags unpause ocho_en_reschedule
docker compose exec scheduler airflow dags trigger ocho_en_reschedule --run-id prueba1
sleep 20
docker compose exec scheduler airflow dags trigger tarea_suelta --run-id prueba2
sleep 15
docker compose exec scheduler airflow tasks states-for-dag-run ocho_en_reschedule prueba1 | cut -c1-90
docker compose exec scheduler airflow tasks states-for-dag-run tarea_suelta prueba2 | cut -c1-90

# === Si el fichero no llega: timeout y soft_fail ===

sleep 20
docker compose exec scheduler airflow dags unpause espera_informe
docker compose exec scheduler airflow dags trigger espera_informe --run-id prueba1
sleep 40
docker compose exec scheduler airflow tasks states-for-dag-run espera_informe prueba1 | grep informe | sort | cut -c1-90

# === Una condición propia con @task.sensor ===

sleep 20
docker compose exec scheduler airflow dags unpause hay_pedidos
docker compose exec scheduler airflow dags trigger hay_pedidos --run-id prueba1
sleep 25
docker compose exec scheduler airflow tasks states-for-dag-run hay_pedidos prueba1 | cut -c1-90
docker compose logs scheduler | grep -o "Pedidos del 10 de marzo: [0-9]*"
