# Operadores personalizados en Apache Airflow

Convertir una comprobación repetida en un operador propio en plugins/, con template_fields y todo el trabajo en execute. Probarlo fuera de un DAG con execute(context={}) y saber cuándo basta una función @task en lugar de un operador.

- `dags/parte_csv_app.py`
- `dags/parte_csv_tienda.py`
- `dags/parte_csv_web.py`
- `dags/prueba_operador.py`
- `plugins/comprobar_csv.py`
- `plugins/comprobar_csv_roto.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 05-operadores/05-custom-operators
```
