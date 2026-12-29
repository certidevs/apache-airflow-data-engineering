#!/usr/bin/env bash
# Airflow con almacenamiento cloud S3 GCS y Azure Blob: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/01-almacenamiento-cloud
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Preparar un almacén S3 en tu Docker ===

docker compose up -d --build --wait

# === Un mismo código para el disco y para el almacén ===

docker compose exec scheduler airflow dags test almacenamiento_cloud 2>&1 \
  | grep -oE "Returned value was: \{[^}]*\}"

docker compose exec scheduler python -c "
from airflow.sdk import ObjectStoragePath as P
for f in sorted(P('s3://aws_default@ventas/marzo/').iterdir()):
    print(f.name, f.stat()['size'])
" | grep -v "\[info"

# === La conexión y el error de la dirección ===

docker compose exec \
  -e AIRFLOW_CONN_AWS_DEFAULT='aws://brujula:brujula-secreto@/?region_name=us-east-1' \
  scheduler airflow dags test almacenamiento_cloud 2>&1 \
  | grep -oE "PermissionError: .*"

# === Un cubo que no existe ===

docker compose exec scheduler python -c "
from airflow.sdk import ObjectStoragePath as P
print(list(P('s3://aws_default@ventass/marzo/').iterdir()))
" 2>&1 | grep -v "\[info" | tail -n 1
docker compose exec scheduler python -c "
from airflow.sdk import ObjectStoragePath as P
print(P('s3://aws_default@ventass/marzo/web.csv').read_text())
" 2>&1 | grep -v "\[info" | tail -n 1

# === Esperar a que el fichero llegue ===

# Espera a que Airflow lea el DAG nuevo, y después lo activa
until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q espera_pedidos_web; do sleep 2; done
docker compose exec scheduler airflow dags unpause espera_pedidos_web
docker compose exec scheduler python -c "
from airflow.sdk import ObjectStoragePath as P
P('s3://aws_default@ventas/marzo/web.csv').unlink()
"
docker compose exec scheduler airflow dags trigger --run-id espera-web espera_pedidos_web
sleep 30
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain espera_pedidos_web espera-web

docker compose exec scheduler airflow dags test almacenamiento_cloud > /dev/null 2>&1
sleep 20
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain espera_pedidos_web espera-web

# === Tu turno ===

docker compose exec scheduler airflow dags test almacenamiento_cloud 2>&1 \
  | grep -oE "NotADirectoryError: .*" | head -n 1
