# XCom en Apache Airflow

Busca en la interfaz y en la base de metadatos lo que devolvió una tarea, mide cuánto ocupa un XCom grande y pasa solo la ruta de un fichero en vez de los datos.

- `dags/xcom_pedidos.py`
- `dags/xcom_pull.py`
- `dags/xcom_reintento.py`
- `dags/xcom_ruta.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 04-xcom-taskflow/02-xcom
```
