#!/usr/bin/env bash
# KubernetesPodOperator en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 08-integraciones/06-kubernetes-pod-operator
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Un clúster dentro de Docker ===

docker compose down -v --remove-orphans

mkdir -p kube
docker compose up -d --build --wait

kind create cluster --name airflow-pods

kind get kubeconfig --internal --name airflow-pods > kube/config
docker network connect brujula-k8s airflow-pods-control-plane

kubectl create secret generic secreto-brujula --from-literal=clave=cumbre-local-2026
kubectl wait --for=condition=Ready nodes --all --timeout=180s

# === Un pod por tarea ===

kubectl create configmap brujula-pedidos \
  --from-file=pedidos.csv=datos/pedidos.csv

sleep 30
docker compose exec scheduler airflow dags unpause pods_pedidos >/dev/null
docker compose exec scheduler airflow dags trigger pods_pedidos >/dev/null
sleep 60

kubectl wait --for=delete pods --all --timeout=120s
kubectl get events --sort-by=.lastTimestamp --no-headers \
  | grep contar-pedidos | awk '{print $2, $3, $4}'
kubectl get pods

docker compose logs scheduler 2>&1 | grep "\[info" | sed 's/.*\[info *\] //' \
  | grep "hola desde\|valor recibido" | uniq | tail -n 2

# === Memoria: el pod que se queda sin ella ===

sleep 30
docker compose exec scheduler airflow dags unpause pods_memoria >/dev/null
docker compose exec scheduler airflow dags trigger pods_memoria >/dev/null
sleep 60

pod=$(kubectl get pods --sort-by=.metadata.creationTimestamp -o name \
  | grep reservar | tail -n 1)
kubectl describe $pod | grep -E "Reason:|Exit Code|memory:"

kubectl delete pods --all

# === Secretos de Kubernetes ===

sleep 30
docker compose exec scheduler airflow dags unpause pods_secreto >/dev/null
docker compose exec scheduler airflow dags trigger pods_secreto >/dev/null
sleep 60
docker compose logs scheduler 2>&1 | grep "\[info" | grep longitud | tail -n 1
kubectl get pods

# === Tu turno ===

sleep 30
docker compose exec scheduler airflow dags trigger pods_memoria >/dev/null
sleep 60
kubectl get pods --sort-by=.metadata.creationTimestamp
