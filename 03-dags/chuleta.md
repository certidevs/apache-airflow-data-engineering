# Chuleta: DAG, ramas, planificación y reintentos

## Parámetros frecuentes de `@dag`

| Parámetro | Para qué sirve |
| --- | --- |
| `dag_id` | Identificador único del DAG (si se omite, toma el nombre de la función) |
| `schedule` | Cuándo se ejecuta (`None`, cron, `CronDataIntervalTimetable`, `Asset`) |
| `start_date` | Fecha fija con zona horaria (`pendulum.datetime(..., tz="Europe/Madrid")`) |
| `catchup` | Si `True`, rellena los intervalos perdidos desde `start_date` |
| `max_active_runs` | Límite de ejecuciones simultáneas del mismo DAG |
| `dagrun_timeout` | Tiempo máximo total de una ejecución |
| `default_args` | Valores por defecto heredados por las tareas (`retries`, `retry_delay`) |
| `params` | Parámetros tipados (`Param`) editables al lanzar a mano |
| `tags` | Etiquetas para filtrar en la interfaz |

## Reglas de disparo (`TriggerRule`)

| Regla | Cuándo arranca la tarea |
| --- | --- |
| `all_success` | Todas las anteriores terminaron bien (por defecto) |
| `all_failed` | Todas las anteriores fallaron |
| `all_done` | Todas terminaron, en cualquier estado (útil para limpieza) |
| `one_success` | Al menos una anterior terminó bien |
| `one_failed` | Al menos una anterior falló |
| `none_failed` | Ninguna falló ni quedó en `upstream_failed` (admite `skipped`) |
| `none_failed_min_one_success` | Ninguna falló y al menos una terminó bien (ideal tras ramas) |

## Diferencia entre *timetables* cron

| Planificación | Qué día representa `data_interval.start` |
| --- | --- |
| `"0 6 * * *"` (`CronTriggerTimetable`) | El mismo día en que corre el DAG |
| `CronDataIntervalTimetable("0 6 * * *", timezone=...)` | El día anterior (intervalo cerrado antes de las seis) |
