# Tipos de Executor en Airflow

Identificar dónde corre cada tarea con LocalExecutor y ver cómo parallelism forma colas. Comprobar qué pasa con las tareas en marcha al reiniciar el scheduler. Explicar qué añaden Celery y Kubernetes y qué cuestan, y asignar un executor a una tarea.

- `dags/parte_concurrente.py`
- `dags/parte_en_un_pod.py`
- `dags/parte_largo.py`
- `override.yaml`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/01-executors
```
