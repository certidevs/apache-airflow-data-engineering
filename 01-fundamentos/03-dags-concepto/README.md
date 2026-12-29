# Concepto de DAG en Airflow

Distingue DAG, tarea, ejecución e instancia de tarea, declara dependencias con
`>>` y reproduce el error de ciclo al importar.

- `dags/recuento_diario.py`: DAG con dos tareas ordenadas con `>>`.
- `dags/ciclo.py`: ejemplo intencional de ciclo que detecta `list-import-errors`.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 01-fundamentos/03-dags-concepto
```
