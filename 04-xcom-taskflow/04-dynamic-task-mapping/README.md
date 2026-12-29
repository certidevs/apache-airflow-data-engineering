# Dynamic Task Mapping en Apache Airflow

Lista los ficheros de marzo y crea una copia de la tarea por fichero con expand(), con nombre propio, y recupera solo la copia rota cuando un fichero falla.

- `dags/canales_kwargs.py`
- `dags/canales_marzo.py`
- `dags/canales_rompe.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 04-xcom-taskflow/04-dynamic-task-mapping
```
