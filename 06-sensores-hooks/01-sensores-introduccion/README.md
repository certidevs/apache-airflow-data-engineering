# Introducción a sensores en Apache Airflow

Espera al fichero del proveedor con un FileSensor, elige entre poke y reschedule y decide qué pasa si el fichero no llega.

- `dags/espera_informe.py`
- `dags/esperando_fichero.py`
- `dags/hay_pedidos.py`
- `dags/ocho_en_poke.py`
- `dags/ocho_en_reschedule.py`
- `dags/tarea_suelta.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 06-sensores-hooks/01-sensores-introduccion
```
