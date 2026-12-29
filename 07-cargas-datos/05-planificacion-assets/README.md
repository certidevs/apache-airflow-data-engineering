# Planificar por datos con assets

El informe de las siete sale vacío el día que la carga se retrasa. Con un Asset("ventas") en los outlets de la carga y schedule=[Asset("ventas")] en el informe, sale cuando llega el dato, y solo si la revisión pasa.

- `dags/cargar_ventas.py`
- `dags/informe_hora.py`
- `dags/informe_ventas.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/05-planificacion-assets
```
