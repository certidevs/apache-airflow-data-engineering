# Airflow con APIs REST usando SimpleHttpOperator y HttpHook

Lee el catálogo de Brújula por páginas desde una API que solo atiende dos llamadas a la vez, guarda la clave en una conexión y reparte las llamadas con un pool.

- `api/servidor.py`
- `compose.override.yaml`
- `dags/catalogo_api.py`
- `dags/errores_api.py`
- `dags/rafaga_api.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/02-apis-rest
```
