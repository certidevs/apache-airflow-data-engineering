# Airflow con Apache Spark

Lanza un script de Spark con SparkSubmitOperator y un cálculo con @task.pyspark y Spark Connect. Comprueba qué pasa con versiones distintas y si parar la tarea para el trabajo.

- `Dockerfile`
- `compose.override.yaml`
- `dags/scripts/ventas_por_mes.py`
- `dags/ventas_connect.py`
- `dags/ventas_spark.py`
- `scripts/cluster.sh`
- `scripts/parar_tarea.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/04-spark
```
