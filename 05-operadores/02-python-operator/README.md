# PythonOperator en Apache Airflow

Decidir cuándo una función Python se ejecuta con @task y cuándo aislada con @task.virtualenv o @task.external_python. Crear un entorno con una versión de pandas distinta de la de la imagen, medir lo que cuesta y saber qué no viaja al otro entorno: los objetos de Airflow ni los import de fuera de la función.

- `dags/parte_python.py`
- `dags/prueba_aislado.py`
- `dags/prueba_aislado_roto.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 05-operadores/02-python-operator
```
