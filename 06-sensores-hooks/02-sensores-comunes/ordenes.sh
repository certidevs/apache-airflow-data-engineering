#!/usr/bin/env bash
# FileSensor, HttpSensor, ExternalTaskSensor y SqlSensor en Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 06-sensores-hooks/02-sensores-comunes
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Preparar el entorno ===

docker compose exec scheduler airflow connections add fs_default --conn-type fs --conn-extra '{"path":"/"}'

# === FileSensor: esperar un fichero ===

sleep 20
docker compose exec scheduler airflow dags unpause esperar_fichero
docker compose exec scheduler airflow dags trigger esperar_fichero --run-id prueba1
sleep 10
mkdir -p trabajo/entrada
cp datos/canales/web.csv trabajo/entrada/
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_fichero prueba1 | cut -c1-90
docker compose logs scheduler | grep -o "Filas de Web: [0-9]*"

# === SqlSensor: esperar una fila en la base de datos ===

docker compose exec postgres psql -U brujula -c "CREATE TABLE IF NOT EXISTS ventas (pedido_id integer PRIMARY KEY, dia date NOT NULL, canal text NOT NULL, estado text NOT NULL, importe numeric(10,2) NOT NULL)"

sleep 20
docker compose exec scheduler airflow dags unpause esperar_fila
docker compose exec scheduler airflow dags trigger esperar_fila --run-id prueba1
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_fila prueba1 | cut -c1-90
docker compose exec postgres psql -U brujula -c "INSERT INTO ventas VALUES (50001, '2025-03-10', 'Tienda', 'Entregado', 10.00)"
sleep 40
docker compose exec scheduler airflow tasks states-for-dag-run esperar_fila prueba1 | cut -c1-90

# === HttpSensor: esperar a que conteste un servicio ===

docker compose exec scheduler curl -s -w "\n" http://api-server:8080/api/v2/version

docker compose exec scheduler airflow connections add api_brujula --conn-type http --conn-host api-server --conn-port 8080 --conn-schema http

sleep 20
docker compose exec scheduler airflow dags unpause esperar_api
docker compose exec scheduler airflow dags trigger esperar_api --run-id prueba1
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_api prueba1 | cut -c1-90

docker compose exec scheduler airflow connections add api_apagada --conn-type http --conn-host api-server --conn-port 9999 --conn-schema http

sleep 20
docker compose exec scheduler airflow dags unpause esperar_apagado
docker compose exec scheduler airflow dags trigger esperar_apagado --run-id prueba1
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_apagado prueba1 | grep reintentos | sort | cut -c1-90

# === ExternalTaskSensor: esperar a otro DAG ===

sleep 20
docker compose exec scheduler airflow dags unpause parte_diario
docker compose exec scheduler airflow dags unpause esperar_parte
docker compose exec scheduler airflow dags trigger parte_diario --logical-date 2025-03-10T06:00:00+01:00 --run-id lunes
docker compose exec scheduler airflow dags trigger esperar_parte --logical-date 2025-03-10T07:00:00+01:00 --run-id lunes
sleep 45
docker compose exec scheduler airflow tasks states-for-dag-run esperar_parte lunes | cut -c1-90

docker compose exec scheduler airflow dags trigger esperar_parte --run-id a_mano
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run esperar_parte a_mano | cut -c1-90
docker compose logs scheduler | grep -o "Poking for tasks.*\.\.\." | tail -1

# === Tu turno ===

docker compose exec postgres psql -U brujula -c "DELETE FROM ventas"
docker compose exec scheduler airflow dags trigger esperar_fila --run-id turno1
docker compose exec postgres psql -U brujula -c "INSERT INTO ventas VALUES (50002, '2025-03-10', 'Tienda', 'Entregado', 10.00)"
docker compose exec postgres psql -U brujula -c "INSERT INTO ventas VALUES (50003, '2025-03-10', 'Web', 'Entregado', 10.00)"
