# Reintentos y tiempos máximos

Configura en Airflow 3 los reintentos con espera creciente, corta las tareas colgadas con tiempos máximos y decide con una política qué errores merece la pena repetir.

- `dags/colgada.py`
- `dags/reintentos.py`
- `dags/reintentos_politica.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 03-dags/07-reintentos-timeouts
```
