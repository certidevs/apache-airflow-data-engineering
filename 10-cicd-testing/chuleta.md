# Chuleta: pruebas, CI/CD, *bundles* y migración

## Niveles de prueba de un DAG

| Nivel | Qué comprueba | Necesita base externa |
| --- | --- | --- |
| Estático (`ruff AIR30,AIR31`) | Código retirado u obsoleto | No |
| Importación (`DagBag`) | Errores de sintaxis, ciclos y nombres inexistentes | No |
| Grafo | Existencia de tareas y orden (`downstream_task_ids`) | No |
| Unidad y *mocks* | Lógica en `Decimal`, operadores con `execute(context={})` | No |
| Integración (`dag.test()` / PostgreSQL) | Doble carga idempotente y ejecución completa | Sí (temporal) |

## Equivalencias clave al migrar DAG heredados

| Patrón antiguo | Patrón actual | Riesgo si no cambias |
| --- | --- | --- |
| `schedule_interval="0 6 * * *"` | `schedule="0 6 * * *"` o `CronDataIntervalTimetable` | Falla al cargar o procesa otro día |
| `PostgresOperator(..., postgres_conn_id=)` | `SQLExecuteQueryOperator(..., conn_id=)` | `ModuleNotFoundError` al importar |
| `context["execution_date"]` | `context["logical_date"]` | `KeyError` al ejecutar |
| `sla_miss_callback` | `DeadlineAlert` en `deadline=` | No dispara ninguna alerta |
| `create_session()` | Llamadas a `/api/v2` | Sin acceso a metadatos desde *workers* |

## Bundles de DAG

| Bundle | Guarda versión (commit) | Qué corre al repetir ayer |
| --- | --- | --- |
| `LocalDagBundle` / S3 / GCS | No | El código actual |
| `GitDagBundle` | Sí (SHA del commit) | El commit original |
