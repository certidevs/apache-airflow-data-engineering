# Airflow con dbt para transformaciones de datos

Lanza los modelos de Brújula con dbt desde Airflow, primero en una tarea y después con Cosmos, que crea una tarea por cada modelo y cada prueba.

- `Dockerfile`
- `compose.override.yaml`
- `dags/carga_ventas.py`
- `dags/ventas_bash.py`
- `dags/ventas_cosmos.py`
- `dbt/dbt_project.yml`
- `dbt/models/schema.yml`
- `dbt/models/ventas_por_canal.sql`
- `dbt/models/ventas_por_dia.sql`
- `dbt/profiles.yml`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/03-dbt
```
