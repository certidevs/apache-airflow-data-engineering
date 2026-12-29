#!/usr/bin/env bash
# Secrets backends en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/03-secrets-backends
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Vault en un contenedor de prácticas ===

docker compose up -d --wait
docker compose exec scheduler airflow config get-value secrets backend

# === La conexión, dentro de Vault ===

docker compose exec vault vault kv put secret/connections/brujula \
  conn_uri='postgresql://brujula:cumbre_local@postgres:5432/brujula'

docker compose up -d --wait

docker compose exec scheduler airflow dags unpause pedidos_en_base
docker compose exec scheduler airflow dags trigger pedidos_en_base --run-id vault
sleep 20
docker compose exec scheduler airflow connections get brujula -o yaml | grep password
docker compose exec scheduler cat /opt/airflow/logs/dag_id=pedidos_en_base/run_id=vault/task_id=conectar/attempt=1.log | grep -o 'Conectado[^"]*'

# === El orden de búsqueda ===

docker compose exec vault vault kv put secret/connections/brujula \
  conn_uri='postgresql://brujula:clave_de_vault@postgres:5432/brujula'
docker compose up -d --wait
docker compose exec scheduler airflow connections add brujula \
  --conn-uri postgresql://brujula:clave_de_la_base@postgres:5432/brujula

docker compose exec scheduler printenv AIRFLOW_CONN_BRUJULA
docker compose exec scheduler airflow connections export - --file-format env
docker compose exec scheduler airflow connections get brujula -o yaml | grep password

# === Los dos fallos que no dan error ===

docker compose stop vault
docker compose exec scheduler airflow connections get brujula -o yaml | grep password
docker compose exec scheduler airflow dags trigger pedidos_en_base --run-id sinvault
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run pedidos_en_base sinvault -o plain
docker compose exec scheduler cat /opt/airflow/logs/dag_id=pedidos_en_base/run_id=sinvault/task_id=conectar/attempt=1.log | grep -o "Failed to resolve 'vault'"

docker compose start vault
sleep 5
docker compose exec vault vault kv put secret/conexiones/brujula \
  conn_uri='postgresql://brujula:clave_de_vault@postgres:5432/brujula'
docker compose exec scheduler airflow connections get brujula -o yaml | grep password

# === Cambiar una contraseña sin reiniciar ===

docker compose exec vault vault kv put secret/connections/brujula \
  conn_uri='postgresql://brujula:cumbre_local@postgres:5432/brujula'
docker compose exec postgres psql -U airflow -c "ALTER ROLE brujula PASSWORD 'cumbre_nueva'"
docker compose exec scheduler airflow dags trigger pedidos_en_base --run-id antigua
sleep 20

docker compose exec vault vault kv put secret/connections/brujula \
  conn_uri='postgresql://brujula:cumbre_nueva@postgres:5432/brujula'
docker compose exec scheduler airflow dags trigger pedidos_en_base --run-id nueva
sleep 20
docker compose exec scheduler airflow dags list-runs pedidos_en_base -o plain

# === Lo que se tapa en los registros ===

docker compose exec scheduler airflow dags unpause enmascarar
docker compose exec scheduler airflow dags trigger enmascarar --run-id tapado
sleep 20
docker compose exec scheduler cat /opt/airflow/logs/dag_id=enmascarar/run_id=tapado/task_id=imprimir/attempt=1.log \
  | grep -o '"event":"[^"]*"' | grep -E 'clave|contraseña|short'

# === Tu turno ===

docker compose exec vault vault kv put secret/variables/canal_preferido value=web
docker compose exec scheduler airflow variables get canal_preferido
