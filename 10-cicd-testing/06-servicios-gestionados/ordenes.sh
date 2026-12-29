#!/usr/bin/env bash
# Servicios gestionados de Apache Airflow en la nube: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en cualquier carpeta.

# === Amazon MWAA ===

aws s3 sync dags/ s3://brujula-mwaa/dags/ \
  --exclude "*.pyc" --exclude "__pycache__/*"

# === Google Managed Service for Apache Airflow ===

gcloud composer environments storage dags import \
  --environment brujula-prod \
  --location europe-west1 \
  --source ./dags/
