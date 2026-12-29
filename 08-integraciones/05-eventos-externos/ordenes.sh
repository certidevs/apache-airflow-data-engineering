#!/usr/bin/env bash
# Lanzar un DAG con un mensaje: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/05-eventos-externos
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Kafka junto a Airflow ===

docker compose up -d --build --wait

docker compose exec kafka /opt/kafka/bin/kafka-topics.sh \
  --bootstrap-server localhost:9092 --create --topic pedidos

docker compose exec scheduler airflow connections add kafka_default \
  --conn-type kafka \
  --conn-extra '{"bootstrap.servers":"kafka:9092","group.id":"pedidos-airflow"}'

# === El DAG que espera un mensaje ===

sleep 30
docker compose exec scheduler airflow dags unpause pedidos_kafka >/dev/null
sleep 60
docker compose exec scheduler airflow dags list | grep pedidos_kafka

# === Un mensaje, una ejecución ===

head -n 1 pedidos.jsonl \
  | docker compose exec -T kafka /opt/kafka/bin/kafka-console-producer.sh \
    --bootstrap-server localhost:9092 --topic pedidos
sleep 30
docker compose exec scheduler airflow dags list-runs pedidos_kafka -o plain \
  | awk '{print $2, $3}'
docker compose exec postgres psql -U brujula -d brujula -c "SELECT * FROM ventas"

# === Un mensaje repetido ===

head -n 1 pedidos.jsonl \
  | docker compose exec -T kafka /opt/kafka/bin/kafka-console-producer.sh \
    --bootstrap-server localhost:9092 --topic pedidos
sleep 30
docker compose exec scheduler airflow dags list-runs pedidos_kafka -o plain \
  | awk '{print $2, $3}'
docker compose exec postgres psql -U brujula -d brujula -c "SELECT * FROM ventas"

# === Doce mensajes de golpe ===

sed -n '2,13p' pedidos.jsonl \
  | docker compose exec -T kafka /opt/kafka/bin/kafka-console-producer.sh \
    --bootstrap-server localhost:9092 --topic pedidos
sleep 90
docker compose exec scheduler airflow dags list-runs pedidos_kafka -o plain \
  | grep -c asset_triggered
docker compose exec postgres psql -U brujula -d brujula \
  -c "SELECT count(*) FROM ventas"

# === Con el triggerer parado ===

docker compose stop triggerer
sed -n '14,15p' pedidos.jsonl \
  | docker compose exec -T kafka /opt/kafka/bin/kafka-console-producer.sh \
    --bootstrap-server localhost:9092 --topic pedidos
sleep 10
docker compose exec kafka /opt/kafka/bin/kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 --describe --group pedidos-airflow

docker compose start triggerer
sleep 60
docker compose exec kafka /opt/kafka/bin/kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 --describe --group pedidos-airflow
docker compose exec postgres psql -U brujula -d brujula -c "SELECT * FROM ventas"

# === Tu turno ===

cat nuevos.jsonl \
  | docker compose exec -T kafka /opt/kafka/bin/kafka-console-producer.sh \
    --bootstrap-server localhost:9092 --topic pedidos
sleep 20
docker compose exec scheduler airflow dags list-runs pedidos_kafka -o plain \
  | grep -c asset_triggered
docker compose exec postgres psql -U brujula -d brujula \
  -c "SELECT * FROM ventas"
