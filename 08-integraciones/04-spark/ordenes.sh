#!/usr/bin/env bash
# Airflow con Apache Spark: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/04-spark
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un clúster de Spark junto a Airflow ===

docker compose down -v --remove-orphans
chmod -R a+rwX trabajo
docker compose up -d --build --wait
until bash scripts/cluster.sh | grep -q "SparkConnectServer RUNNING"; do sleep 2; done

bash scripts/cluster.sh

# === SparkSubmitOperator ===

docker compose exec scheduler airflow connections add spark_default \
  --conn-type spark --conn-host spark-master --conn-port 7077 \
  2>&1 | grep -vE "\[(info|warning)"

until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q ventas_spark; do sleep 2; done
docker compose exec scheduler airflow dags unpause ventas_spark
docker compose exec scheduler airflow dags trigger --run-id submit-1 \
  ventas_spark >/dev/null
sleep 120
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_spark submit-1
bash scripts/cluster.sh

cat trabajo/spark/ventas-2025/part-*.csv

# === @task.pyspark y Spark Connect ===

docker compose exec scheduler airflow connections add spark_connect \
  --conn-type spark_connect --conn-host spark-connect --conn-port 15002 \
  2>&1 | grep -vE "\[(info|warning)"

until docker compose exec scheduler airflow dags list 2>/dev/null \
  | grep -q ventas_connect; do sleep 2; done
docker compose exec scheduler airflow dags unpause ventas_connect
docker compose exec scheduler airflow dags trigger --run-id connect-1 \
  ventas_connect >/dev/null
sleep 40
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_connect connect-1
bash scripts/cluster.sh

# === Dos versiones de PySpark ===

docker compose exec scheduler python -m pip install -q "pyspark[connect]==4.0.1"

docker compose exec scheduler airflow dags trigger --run-id version-1 \
  ventas_spark >/dev/null
sleep 100
docker compose exec scheduler airflow dags trigger --run-id version-2 \
  ventas_connect >/dev/null
sleep 40

docker compose exec scheduler grep -rhoE \
  "All masters are unresponsive[^\"]*|Cannot call methods on a stopped SparkContext" \
  /opt/airflow/logs/dag_id=ventas_spark/run_id=version-1/ | sort -u
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_spark version-1
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_connect version-2

docker compose up -d --force-recreate --wait scheduler
docker compose exec scheduler python -c "import pyspark; print(pyspark.__version__)"

# === ¿Se para el trabajo al parar la tarea? ===

perl -pi -e 's/"--pausa", "0"/"--pausa", "300"/' dags/ventas_spark.py
sleep 40
docker compose exec scheduler airflow dags trigger --run-id parar-1 \
  ventas_spark >/dev/null
sleep 45
bash scripts/cluster.sh

bash scripts/parar_tarea.sh ventas_spark parar-1 ventas_por_mes
sleep 25
docker compose exec scheduler airflow tasks states-for-dag-run \
  -o plain ventas_spark parar-1
bash scripts/cluster.sh

perl -pi -e 's/"--pausa", "300"/"--pausa", "0"/' dags/ventas_spark.py

# === Tu turno ===

perl -pi -e 's/cores": "1"/cores": "2"/' dags/ventas_spark.py
sleep 40
docker compose exec scheduler airflow dags trigger --run-id turno-1 \
  ventas_spark >/dev/null
sleep 45
bash scripts/cluster.sh

bash scripts/parar_tarea.sh ventas_spark turno-1 ventas_por_mes
perl -pi -e 's/cores": "2"/cores": "1"/' dags/ventas_spark.py
docker compose down -v
