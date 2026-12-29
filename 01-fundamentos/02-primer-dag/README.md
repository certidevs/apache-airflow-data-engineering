# Primer DAG en Apache Airflow

Escribe un DAG de dos tareas con `@dag` y `@task`, comprueba que Airflow lo
ha leído, lánzalo desde la terminal y reproduce el fallo silencioso de olvidar
la llamada final.

- `dags/mi_primer_dag.py`: el DAG completo de la lección.
- `dags/sin_llamada.py`: ejemplo intencional de fallo sin la llamada final.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 01-fundamentos/02-primer-dag
```
