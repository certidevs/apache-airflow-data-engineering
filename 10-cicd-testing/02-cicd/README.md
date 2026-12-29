# CI/CD para Apache Airflow con GitHub Actions

Flujo de GitHub Actions con `ruff`, `DagBag` y `pytest`, más los dos ejemplos
que muestran qué detecta `ruff` y qué solo atrapa la importación real.

- `.github/workflows/ci.yml`: flujo de comprobación y publicación condicionada al verde.
- `dags/viejo_ruff.py`: ejemplo de import sin usar para probar `ruff --fix`.
- `dags/pasa_ruff_falla_import.py`: ejemplo intencional que pasa `ruff` pero falla en `DagBag`.
- `pyproject.toml`: reglas `AIR30` y `AIR31` y rutas de `pytest`.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 10-cicd-testing/02-cicd
```
