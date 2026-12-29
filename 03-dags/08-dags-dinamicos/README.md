# DAGs dinámicos en Apache Airflow

Genera en Airflow 3 un DAG por fichero a partir de una lista en YAML, mantén estables el orden y los dag_id y evita las consultas caras en cada lectura.

- `dags/dinamicos.py`
- `dags/lista_bd.py`
- `dags/orden_set.py`
- `dags/plan.yaml`
- `dags/una_tarea.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 03-dags/08-dags-dinamicos
```
