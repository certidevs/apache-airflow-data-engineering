# Cargas que se pueden repetir

Lanzas la carga del 10 de marzo dos veces y la tabla queda con 18 filas. Borrar el día e insertar en la misma transacción la deja en 9, una clave primaria con ON CONFLICT actualiza en vez de duplicar y max_active_runs evita que dos ejecuciones se pisen.

- `dags/cargar_a_la_vez.py`
- `dags/cargar_idempotente.py`
- `dags/pedidos_del_dia.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/02-cargas-idempotentes
```
