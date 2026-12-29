#!/usr/bin/env bash
# Versiones de un DAG y DAG bundles: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 10-cicd-testing/03-dag-bundles-versionado
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Prepara un repositorio Git local al lado de Brújula ===

git init --bare -b main repo-dags.git
mkdir -p ../trabajo-git && cd ../trabajo-git
git init -b main
git config user.name "Equipo Brujula"
git config user.email "datos@brujula.example"

git add parte_versionado.py
git commit -m "v1: extraer, revisar y publicar"
git remote add origin ../brujula-apache-airflow/repo-dags.git
git push -u origin main

# === Consulta la versión de cada bundle ===

TOKEN=$(curl -s -X POST http://localhost:8080/auth/token \
  -H 'Content-Type: application/json' \
  -d '{"username":"admin","password":"brujula"}' \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])')

curl -s -H "Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/v2/dagBundles

# === Lanza v1, quita una tarea y repite ayer ===

curl -s -H "Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/v2/dags/parte_local/dagVersions
curl -s -H "Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/v2/dags/parte_versionado/dagVersions
