# La API de Airflow

Lanzar un DAG desde un programa de Python con la API v2: pedir el token, crear la ejecución y esperar a que termine. Provocar y reconocer los errores 401, 404 y 422. Cambiar un parámetro de la ejecución con conf, crear un usuario solo para el programa y hacer lo mismo desde la terminal con airflowctl.

- `compose.override.yaml`
- `dags/carga_dia.py`
- `lanzar_carga.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/08-api-publica
```
