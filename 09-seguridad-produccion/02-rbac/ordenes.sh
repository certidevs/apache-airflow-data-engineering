#!/usr/bin/env bash
# RBAC y control de acceso en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/02-rbac
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose -f compose.yaml -f override.yaml up -d --wait

# === El gestor que trae Airflow ===

docker compose logs api-server | grep "Password for user"

# === Ana y Luis, las mismas tres pruebas ===

bash comprobar_acceso.sh

docker compose exec scheduler airflow users list

# === Cambiar al gestor FAB ===

docker compose -f compose.yaml -f override.yaml -f override-fab.yaml up -d --wait --force-recreate api-server scheduler dag-processor triggerer
docker compose exec scheduler airflow fab-db migrate

docker compose exec scheduler airflow users create -u admin -f Admin -l Brújula \
  -e admin@brujula.example -p brujula -r Admin
docker compose exec scheduler airflow users create -u ana -f Ana -l García \
  -e ana@brujula.example -p brujula-ana -r Viewer
docker compose exec scheduler airflow users list

# === Un DAG que solo ve un equipo ===

docker compose exec scheduler airflow roles create Ventas
docker compose exec scheduler airflow users create -u vera -f Vera -l Soto \
  -e vera@brujula.example -p brujula-vera -r Ventas

bash quien_ve.sh
