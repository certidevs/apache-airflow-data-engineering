# Comprobador de DAG con informe

Revisa una carpeta de DAG con `DagBag` y comprueba errores de importación,
tareas vacías, `start_date` cuando hay planificación, etiquetas, convenio de
nombres y número mínimo de reintentos. Devuelve el informe en texto o JSON.

- `comprobador.py`: ejecutable desde terminal (`uv run python plantillas/comprobador-dags/comprobador.py <carpeta>`).
- `test_comprobador.py`: pruebas con carpetas temporales.
