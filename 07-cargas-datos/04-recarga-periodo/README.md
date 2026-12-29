# Rehacer un periodo ya cargado

Marzo se cargó contando los pedidos cancelados como venta. Corriges la regla y rehaces los 31 días con airflow backfill create y reprocess-behavior completed, desde la terminal y desde la interfaz, y el total baja de 33.751,66 a 31.921,31 euros.

- `dags/ventas_dia.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/04-recarga-periodo
```
