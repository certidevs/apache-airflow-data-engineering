# TaskFlow avanzado con TaskGroups y múltiples salidas en Airflow

Agrupa tareas por canal con TaskGroup y limpia una tabla temporal con setup y teardown, aunque el trabajo falle.

- `dags/comunes.py`
- `dags/limpieza.py`
- `dags/limpieza_rompe.py`
- `dags/por_canal.py`
- `dags/resumen_marzo.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 04-xcom-taskflow/03-taskflow-avanzado
```
