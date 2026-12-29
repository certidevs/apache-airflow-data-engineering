# KubernetesPodOperator en Apache Airflow

Lanza cada tarea de Airflow como un pod de Kubernetes con KubernetesPodOperator. Qué pasa con sus logs, su memoria y su resultado, y cuándo compensa.

- `Dockerfile`
- `compose.override.yaml`
- `dags/pods_memoria.py`
- `dags/pods_pedidos.py`
- `dags/pods_secreto.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/06-kubernetes-pod-operator
```
