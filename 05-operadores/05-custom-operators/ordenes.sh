#!/usr/bin/env bash
# Operadores personalizados en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 05-operadores/05-custom-operators
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === El entorno de Brújula ===

docker compose up -d --wait

# === Probarlo sin un DAG ===

docker compose exec -T scheduler python3 -c "
import sys; sys.path.insert(0, '/opt/airflow/plugins')
from comprobar_csv import ComprobarCsvOperator
print(ComprobarCsvOperator(task_id='prueba', ruta='/opt/airflow/datos/canales/app.csv').execute(context={}))
"

# === El trabajo va en execute, no en __init__ ===

docker compose exec -T dag-processor sh -c 'grep -h "EnInitOperator.__init__" /opt/airflow/logs/dag_processor/*/dags-folder/prueba_operador.py.log | head -2'
