#!/usr/bin/env bash
# Logging y almacenamiento de logs en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/04-logging
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose up -d --wait

docker compose exec scheduler airflow dags unpause parte_diario
docker compose exec scheduler airflow dags trigger parte_diario --run-id primera
sleep 20
bash ver_registro.sh parte_diario primera escribir_parte

# === El registro vive en un volumen ===

docker compose down
docker volume rm brujula-apache-airflow_registros
docker compose up -d --wait
docker compose exec scheduler airflow tasks states-for-dag-run parte_diario primera -o plain
bash ver_registro.sh parte_diario primera escribir_parte

# === Registros remotos en un S3 de prácticas ===

docker compose up -d --wait
echo 's3.bucket.create -name airflow-logs' | docker compose exec -T seaweedfs weed shell

docker compose exec scheduler airflow dags trigger parte_diario --run-id remota
sleep 30
docker compose exec -T scheduler python - < listar_bucket.py | grep dag_id

docker compose down
docker volume rm brujula-apache-airflow_registros
docker compose up -d --wait
bash ver_registro.sh parte_diario remota escribir_parte

# === El fallo que no se ve en la interfaz ===

docker compose -f compose.yaml -f compose.override.yaml -f clave_mala.yaml up -d --wait
docker compose exec scheduler airflow dags trigger parte_diario --run-id mala
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run parte_diario mala -o plain
docker compose logs scheduler | grep -E "Could not|Forbidden" | head -4

docker compose up -d --wait

# === Niveles y formato ===

docker compose exec scheduler airflow dags unpause parte_con_avisos
docker compose exec scheduler airflow dags trigger parte_con_avisos --run-id avisos
sleep 30
bash ver_registro.sh parte_con_avisos avisos revisar_canales

# === Limpiar la base de metadatos ===

docker compose exec scheduler airflow db clean --dry-run --tables dag_run,task_instance \
  --clean-before-timestamp "$(date -u +%Y-%m-%dT%H:%M:%SZ)" | grep -E "Checking|Found"
