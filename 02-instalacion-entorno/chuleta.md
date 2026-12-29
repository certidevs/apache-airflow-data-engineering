# Chuleta: entorno, configuración y depuración

## Órdenes esenciales de Airflow

| Orden | Qué hace |
| --- | --- |
| `docker compose up -d --wait` | Arranca PostgreSQL y las piezas de Airflow hasta que responden |
| `docker compose exec scheduler airflow dags list` | Lista los DAG cargados y su estado |
| `docker compose exec scheduler airflow dags list-import-errors` | Muestra errores al leer los ficheros de `dags/` |
| `docker compose exec scheduler airflow dags trigger <dag_id>` | Lanza una ejecución manual |
| `docker compose exec scheduler airflow tasks test <dag_id> <task_id> <fecha>` | Ejecuta una sola tarea sin guardar estado |
| `docker compose exec scheduler airflow config list --defaults` | Consulta el valor efectivo de cada opción |
| `docker compose exec scheduler airflow connections list` | Lista las conexiones configuradas |
| `docker compose exec scheduler airflow variables list` | Lista las variables guardadas |

## Orden de precedencia de la configuración

| Prioridad | Origen | Ejemplo |
| --- | --- | --- |
| 1 (gana siempre) | Variable de entorno | `AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL=15` |
| 2 | Orden declarada en `airflow.cfg` | `refresh_interval_cmd = ...` |
| 3 | Valor fijo en `airflow.cfg` | `refresh_interval = 30` |
| 4 | Valor por defecto de Airflow | Definido internamente |

## Convención de nombres para conexiones y variables por entorno

| Elemento | Formato de variable de entorno | Ejemplo |
| --- | --- | --- |
| Configuración | `AIRFLOW__<SECCION>__<CLAVE>` | `AIRFLOW__CORE__LOAD_EXAMPLES=false` |
| Conexión | `AIRFLOW_CONN_<CONN_ID>` | `AIRFLOW_CONN_BRUJULA=postgresql://...` |
| Variable | `AIRFLOW_VAR_<NOMBRE>` | `AIRFLOW_VAR_UMBRAL_PEDIDOS=10` |
