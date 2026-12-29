#!/usr/bin/env bash
# DAGs dinámicos en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 03-dags/08-dags-dinamicos
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un DAG por fichero a partir de una lista ===

docker compose exec scheduler airflow dags unpause cargar_pedidos
docker compose exec scheduler airflow dags trigger cargar_pedidos

# === El orden tiene que ser siempre el mismo ===

for i in 1 2 3 4 5 6 7 8; do
  docker compose exec -T scheduler python -c "print(list({'pedidos.csv', 'lineas_pedido.csv', 'productos.csv'}))"
done | sort | uniq -c

docker compose exec scheduler airflow dags unpause orden_set
docker compose exec scheduler airflow dags trigger orden_set
docker compose restart dag-processor
sleep 40
docker compose exec scheduler airflow dags trigger orden_set

# === Qué no poner fuera de las tareas ===

docker compose exec dag-processor airflow dags report
