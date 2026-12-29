# Catchup, backfill y reruns en Airflow

Recupera en Airflow 3 los días que nadie ejecutó, con catchup o con backfill, elige el rango sin dejarte el último día y repite una tarea sin duplicar el trabajo.

- `dags/ventas_noche.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 03-dags/06-catchup-backfill
```
