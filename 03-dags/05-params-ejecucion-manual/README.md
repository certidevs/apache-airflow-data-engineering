# Lanzar un DAG a mano con parámetros

Lanza un DAG de Airflow 3 a mano para otro día, con --logical-date o con Param, valida lo que escribe quien lo lanza y repite un día que ya se ejecutó.

- `dags/con_ds.py`
- `dags/con_hoy.py`
- `dags/con_param.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 03-dags/05-params-ejecucion-manual
```
