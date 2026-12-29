# Hooks en Apache Airflow

Usa desde Python la conexión guardada en Airflow con PostgresHook, controla las transacciones al cargar datos y escribe un hook propio.

- `dags/cargar_con_hook.py`
- `dags/consulta_fuera.py`
- `dags/mi_hook_api.py`
- `trabajo/prueba_transacciones.py`
- `trabajo/una_transaccion.py`
- `trabajo/ver_conexion.py`
- `trabajo/ver_ventas.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 06-sensores-hooks/03-hooks
```
