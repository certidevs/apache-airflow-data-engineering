#!/usr/bin/env bash
# Deferrable Operators y sensores asíncronos en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 06-sensores-hooks/04-deferrable-operators
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Preparar el entorno ===

docker compose exec scheduler airflow connections add fs_default --conn-type fs --conn-extra '{"path":"/"}'

# === Veinte esperas sin ocupar sitios ===

sleep 20
docker compose exec scheduler airflow dags unpause veinte_diferibles
docker compose exec scheduler airflow dags unpause tarea_suelta
docker compose exec scheduler airflow dags trigger veinte_diferibles --run-id prueba1
sleep 20
docker compose exec scheduler airflow dags trigger tarea_suelta --run-id prueba1
sleep 15
docker compose exec scheduler airflow tasks states-for-dag-run veinte_diferibles prueba1 | grep -c deferred
docker compose exec scheduler airflow tasks states-for-dag-run tarea_suelta prueba1 | cut -c1-90

# === La misma espera en poke ===

sleep 20
docker compose exec scheduler airflow dags unpause veinte_en_poke
docker compose exec scheduler airflow dags trigger veinte_en_poke --run-id prueba1
sleep 20
docker compose exec scheduler airflow dags trigger tarea_suelta --run-id prueba2
sleep 15
docker compose exec scheduler airflow tasks states-for-dag-run veinte_en_poke prueba1 | grep -c running
docker compose exec scheduler airflow tasks states-for-dag-run veinte_en_poke prueba1 | grep -c scheduled
docker compose exec scheduler airflow tasks states-for-dag-run tarea_suelta prueba2 | cut -c1-90

# === Cuánta memoria gasta cada forma ===

sleep 60
mkdir -p trabajo/entrada
for n in $(seq 1 20); do touch trabajo/entrada/falta-$n.csv; done
sleep 40
rm trabajo/entrada/falta-*.csv

sh trabajo/memoria.sh
docker compose exec scheduler airflow dags trigger veinte_diferibles --run-id memoria > /dev/null
sleep 45
sh trabajo/memoria.sh
docker compose exec scheduler airflow dags trigger veinte_en_poke --run-id memoria > /dev/null
sleep 30
sh trabajo/memoria.sh

# === Si el triggerer se para ===

mkdir -p trabajo/entrada
docker compose --progress quiet stop triggerer
cp datos/canales/tienda.csv trabajo/entrada/falta-3.csv
sleep 40
docker compose ps -a --format '{{.Service}} {{.Status}}' | grep triggerer
docker compose exec scheduler airflow tasks states-for-dag-run veinte_diferibles memoria | grep "esperar_3 " | cut -c1-90
docker compose exec scheduler curl -s http://api-server:8080/api/v2/monitor/health | grep -o '"triggerer":{"status":"[a-z]*"'
docker compose --progress quiet start triggerer
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run veinte_diferibles memoria | grep "esperar_3 " | cut -c1-90

# === Un Trigger propio ===

docker compose --progress quiet restart
sleep 45
docker compose exec scheduler airflow dags unpause esperar_con_trigger
docker compose exec scheduler airflow dags trigger esperar_con_trigger --run-id prueba1
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_con_trigger prueba1 | cut -c1-90
cp datos/canales/tienda.csv trabajo/entrada/listo.csv
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_con_trigger prueba1 | cut -c1-90
docker compose logs scheduler | grep -o "Ha llegado .*listo.csv"

# === Lo que pasa si bloqueas el triggerer ===

rm -f trabajo/entrada/listo.csv trabajo/entrada/falta-*.csv
docker compose --progress quiet restart triggerer
docker compose exec scheduler airflow dags trigger veinte_diferibles --run-id bloqueo > /dev/null
sleep 30
docker compose exec scheduler airflow dags trigger esperar_con_trigger --run-id bloqueo > /dev/null
sleep 15
cp datos/canales/tienda.csv trabajo/entrada/falta-4.csv
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run veinte_diferibles bloqueo | grep "esperar_4 " | cut -c1-90
docker compose logs triggerer | grep -o "event loop appears deadlocked.*s)"
