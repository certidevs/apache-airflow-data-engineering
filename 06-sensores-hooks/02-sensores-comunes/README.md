# FileSensor, HttpSensor, ExternalTaskSensor y SqlSensor en Airflow

Elige el sensor según lo que esperas, ya sea un fichero, una fila, un servicio u otro DAG, y evita los dos fallos que dejan la espera sin terminar o la rompen antes de tiempo.

- `dags/esperar_apagado.py`
- `dags/esperar_api.py`
- `dags/esperar_fichero.py`
- `dags/esperar_fila.py`
- `dags/esperar_parte.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 06-sensores-hooks/02-sensores-comunes
```
