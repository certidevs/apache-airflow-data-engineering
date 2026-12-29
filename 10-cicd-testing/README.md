# Módulo 10. CI/CD, testing y despliegue

Material de las seis lecciones del módulo:

- [`01-testing-dags/`](01-testing-dags/): pruebas de DAG con `pytest`, `DagBag`, *mocks*, `ControlFilasOperator` y doble carga en PostgreSQL.
- [`02-cicd/`](02-cicd/): flujo de GitHub Actions con `ruff`, `DagBag`, `pytest` y publicación condicionada al verde.
- [`03-dag-bundles-versionado/`](03-dag-bundles-versionado/): comparación entre `LocalDagBundle` y `GitDagBundle` y recuperación de versiones anteriores.
- [`04-migrar-2-a-3/`](04-migrar-2-a-3/): migración de DAG heredados, reglas `AIR30`/`AIR31` y diferencia entre *timetables* cron.
- [`05-astro-cli/`](05-astro-cli/): órdenes para crear y probar un proyecto local con Astro CLI (`ordenes.sh`).
- [`06-servicios-gestionados/`](06-servicios-gestionados/): sincronización de DAG hacia servicios gestionados en la nube (`ordenes.sh`).

Extras:

- [`chuleta.md`](chuleta.md): niveles de prueba, reglas de `ruff` y tabla de migración.
- [`practicas/`](practicas/): tres prácticas nuevas con sus comprobaciones y `soluciones/`.
