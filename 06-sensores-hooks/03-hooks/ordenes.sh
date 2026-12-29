#!/usr/bin/env bash
# Hooks en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 06-sensores-hooks/03-hooks
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Qué guarda una conexión ===

docker compose exec scheduler python /opt/airflow/trabajo/ver_conexion.py

# === Leer y escribir con PostgresHook ===

sleep 20
docker compose exec scheduler airflow dags unpause cargar_con_hook
docker compose exec scheduler airflow dags trigger cargar_con_hook --run-id prueba1
sleep 25
docker compose exec scheduler airflow tasks states-for-dag-run cargar_con_hook prueba1 | cut -c1-90
docker compose logs scheduler | grep -o "Pedidos: .*\]"

# === Consultar fuera de una tarea ===

sleep 120
docker compose exec dag-processor grep "Running statement" /opt/airflow/logs/dag_processor/latest/dags-folder/consulta_fuera.py.log | cut -c1-120

# === El resultado como DataFrame ===

docker compose exec scheduler python -m pip install polars

docker compose exec scheduler python /opt/airflow/trabajo/ver_ventas.py | grep -v "\[info"

# === run e insert_rows son dos transacciones ===

docker compose exec scheduler python /opt/airflow/trabajo/prueba_transacciones.py | grep -v "\[info"

docker compose exec scheduler airflow dags trigger cargar_con_hook --run-id prueba2
sleep 25
docker compose exec scheduler python /opt/airflow/trabajo/una_transaccion.py | grep -v "\[info"

# === Un hook propio ===

sleep 20
docker compose exec scheduler airflow connections add api_brujula --conn-type http --conn-host api-server --conn-port 8080 --conn-schema http
docker compose exec scheduler airflow dags unpause mi_hook_api
docker compose exec scheduler airflow dags trigger mi_hook_api --run-id prueba1
sleep 20
docker compose logs scheduler | grep -o "Versión del servidor: [0-9.]*"
