# Tuning y rendimiento en Apache Airflow

Medir cuánto tarda una ejecución de veinte tareas y encontrar qué límite la frena. Distinguir parallelism, max_active_tasks, max_active_runs y pool cambiando uno cada vez, y priorizar con priority_weight. Medir lo que cuesta leer un fichero de DAG y sacar de la cabecera lo que no hace falta.

- `compose.override.yaml`
- `dags/lectura_lenta.py`
- `dags/lectura_rapida.py`
- `dags/veinte.py`
- `medir.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/07-rendimiento
```
