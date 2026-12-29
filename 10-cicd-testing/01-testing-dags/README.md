# Testing de DAGs en Apache Airflow con pytest

Cuatro niveles de pruebas con `pytest` para el DAG de ventas de Brújula:
importación con `DagBag`, grafo, lógica en `Decimal` con *mocks* y doble carga
idempotente contra PostgreSQL.

- `dags/carga_ventas.py`: DAG y `ControlFilasOperator` con lógica separada.
- `tests/test_carga.py`: carga con `DagBag` y orden de tareas.
- `tests/test_postgres_mock.py`: lógica `Decimal`, *mock* de `PostgresHook` y prueba del operador.
- `tests/test_postgres.py`: doble carga idempotente (requiere PostgreSQL en marcha).
- `pyproject.toml`: configuración de `pytest`.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 10-cicd-testing/01-testing-dags
```
