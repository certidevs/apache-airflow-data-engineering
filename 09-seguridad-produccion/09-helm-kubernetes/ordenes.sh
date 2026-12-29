#!/usr/bin/env bash
# Airflow con Helm en Kubernetes: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en la carpeta de la lección.

# === Un clúster local y el chart ===

kind create cluster --name brujula
helm repo add apache-airflow https://airflow.apache.org
helm repo update
helm search repo apache-airflow/airflow --versions | head -4

# === Base de datos y claves ===

kubectl apply -f postgres.yaml
kubectl create secret generic airflow-claves \
  --from-literal=api-secret-key="$(openssl rand -hex 16)" \
  --from-literal=jwt-secret="$(openssl rand -hex 32)" \
  --from-literal=fernet-key="$(openssl rand -base64 32 | tr '+/' '-_')"
kubectl create secret generic airflow-base \
  --from-literal=connection=postgresql://airflow:airflow_local@postgres:5432/airflow

# === Leer antes de instalar ===

helm template brujula apache-airflow/airflow --version 1.22.0 -f values.yaml > manifiesto.yaml
grep -E '^kind:' manifiesto.yaml | sort | uniq -c
grep -m3 'image: apache/airflow' manifiesto.yaml
grep -A1 -m1 GIT_SYNC_BRANCH manifiesto.yaml

# === Un valor mal escrito ===

sed 's/^defaultAirflowTag:/defaultAirflowTago:/' values.yaml > mal.yaml
helm template brujula apache-airflow/airflow --version 1.22.0 -f mal.yaml | grep -m2 'image: apache/airflow'

# === Instalar ===

helm install brujula apache-airflow/airflow --version 1.22.0 -f values.yaml --timeout 10m
kubectl get pods

sleep 60
kubectl exec deploy/brujula-scheduler -c scheduler -- airflow dags unpause tutorial_taskflow_api
kubectl exec deploy/brujula-scheduler -c scheduler -- airflow dags trigger tutorial_taskflow_api
sleep 15
kubectl get pods

kubectl port-forward svc/brujula-api-server 8081:8080

# === Un pod que no arranca ===

helm upgrade brujula apache-airflow/airflow --version 1.22.0 -f values.yaml \
  --set defaultAirflowTag=3.4.99 --timeout 1m
kubectl get pods
kubectl describe pod -l job-name=brujula-run-airflow-migrations | grep -m1 'Failed to pull'

# === Volver atrás ===

helm history brujula
helm rollback brujula 1
kubectl delete job brujula-run-airflow-migrations
kubectl delete pod brujula-triggerer-0
sleep 60
kubectl get pods

# === Tu turno ===

helm template brujula apache-airflow/airflow --version 1.22.0 -f values.yaml | grep -A1 -m1 GIT_SYNC_BRANCH

kind delete cluster --name brujula
