# Pasar un DAG de Airflow a una versión nueva

Migra un DAG heredado revisando reglas `AIR30`/`AIR31`, importación real y la
diferencia entre `CronTriggerTimetable` y `CronDataIntervalTimetable`.

- `comparar_timetables.py`: compara el día que procesa cada *timetable*.
- `dags/ventas_heredado.py`: DAG migrado con `CronDataIntervalTimetable`.
- `dags/pasa_ruff_falla_import.py`: ejemplo intencional que pasa `ruff` pero falla en `DagBag`.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 10-cicd-testing/04-migrar-2-a-3
```
