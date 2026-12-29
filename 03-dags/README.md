# Módulo 3. DAG y planificación

Material de las ocho lecciones del módulo:

- [`01-dag-definicion/`](01-dag-definicion/): parámetros esenciales de `@dag` y por qué evitar `datetime.now()` en `start_date`.
- [`02-dependencias/`](02-dependencias/): relaciones `>>`, `<<`, abanico de salida y entrada.
- [`03-ramas-trigger-rules/`](03-ramas-trigger-rules/): ramas condicionales y reglas de disparo (`TriggerRule`).
- [`04-scheduling/`](04-scheduling/): expresiones cron, *timetables*, intervalos de datos y zonas horarias.
- [`05-params-ejecucion-manual/`](05-params-ejecucion-manual/): parámetros con `Param` y ejecuciones manuales.
- [`06-catchup-backfill/`](06-catchup-backfill/): `catchup`, recargas controladas y ejecuciones pendientes.
- [`07-reintentos-timeouts/`](07-reintentos-timeouts/): reintentos, esperas entre intentos y tiempos máximos.
- [`08-dags-dinamicos/`](08-dags-dinamicos/): generación de varios DAG a partir de una lista o YAML.

Extras:

- [`chuleta.md`](chuleta.md): parámetros de `@dag`, reglas de disparo y planificación.
- [`practicas/`](practicas/): tres prácticas nuevas con sus comprobaciones y `soluciones/`.
