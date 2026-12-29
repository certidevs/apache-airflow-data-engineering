# Deferrable Operators y sensores asíncronos en Airflow

Espera veinte cosas a la vez sin ocupar sitios de tarea con deferrable=True, mide la memoria, comprueba qué pasa si el triggerer falla y escribe un Trigger propio.

- `dags/esperar_con_trigger.py`
- `dags/tarea_suelta.py`
- `dags/veinte_diferibles.py`
- `dags/veinte_en_poke.py`
- `plugins/espera_fichero.py`
- `trabajo/memoria.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 06-sensores-hooks/04-deferrable-operators
```
