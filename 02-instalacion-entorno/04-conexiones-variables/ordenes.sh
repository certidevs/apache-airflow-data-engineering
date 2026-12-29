#!/usr/bin/env bash
# Conexiones y variables: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 02-instalacion-entorno/04-conexiones-variables
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === La conexión que ya viene hecha ===

docker compose exec scheduler airflow dags unpause consulta_brujula
docker compose exec scheduler airflow dags trigger consulta_brujula
sleep 20
docker compose exec postgres psql -U brujula -c '\dt'

# === Crear una conexión y equivocarte ===

docker compose exec scheduler airflow tasks test prueba_pruebas contar_ventas 2025-03-10 \
  2>&1 | grep -oE 'password authentication.*|Returned value was: \[[^]]*\]'

# === Si está en los dos sitios ===

docker compose exec scheduler airflow connections get brujula -o plain \
  | grep -oE 'postgres://.*'

# === Lo que se tapa en el registro ===

docker compose exec scheduler airflow tasks test ver_clave imprimir 2025-03-10 \
  2>&1 | grep -E '^(brujula_pruebas|corta):'

# === Variables, dentro de la tarea ===

docker compose exec scheduler airflow variables set canal_preferido App

docker compose exec scheduler airflow tasks test variable_dentro mostrar 2025-03-10 \
  2>&1 | grep "Canal preferido"

# === Fuera de la tarea, en cada lectura ===

sleep 120
docker compose exec scheduler grep LECTURA \
  logs/dag_processor/latest/dags-folder/variable_fuera.py.log \
  | sed -E 's/.*T([0-9:]+).*"event":"([^"]*)".*/\1 \2/' | tail -n 4

# === Tu turno ===

docker compose exec scheduler airflow variables set canal_preferido Tienda
docker compose exec scheduler airflow tasks test variable_dentro mostrar 2025-03-10 \
  2>&1 | grep "Canal preferido"
sleep 40
docker compose exec scheduler grep LECTURA \
  logs/dag_processor/latest/dags-folder/variable_fuera.py.log \
  | sed -E 's/.*T([0-9:]+).*"event":"([^"]*)".*/\1 \2/' | tail -n 2
