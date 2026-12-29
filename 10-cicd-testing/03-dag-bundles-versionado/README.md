# Versiones de un DAG y DAG bundles

Compara `LocalDagBundle` frente a `GitDagBundle` y comprueba qué código se
ejecuta al repetir una ejecución anterior.

- `parte_versionado.py`: primera versión del DAG de tres tareas para el repositorio Git local.
- `bundle-override.yaml`: configuración de Compose para añadir `GitDagBundle`.
- `ordenes.sh`: las órdenes de la lección, en orden.

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 10-cicd-testing/03-dag-bundles-versionado
```
