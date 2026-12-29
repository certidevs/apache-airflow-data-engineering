# Chuleta: seguridad, observabilidad y API pública

## *Endpoints* principales de la API pública

| Método | Ruta | Qué hace |
| --- | --- | --- |
| `POST` | `/auth/token` | Obtiene un *token* JWT enviando usuario y clave |
| `GET` | `/api/v2/monitor/health` | Comprueba el latido de las piezas de Airflow |
| `GET` | `/api/v2/dags` | Lista los DAG registrados |
| `GET` | `/api/v2/dagBundles` | Consulta el estado y la versión de cada *bundle* |
| `GET` | `/api/v2/dags/{dag_id}/dagVersions` | Lista las versiones guardadas de un DAG |
| `POST` | `/api/v2/dags/{dag_id}/dagRuns` | Lanza una ejecución manual con `conf` opcional |
| `GET` | `/api/v2/dags/{dag_id}/dagRuns/{run_id}` | Consulta el estado de una ejecución concreta |

## Qué revisar en producción

| Área | Regla práctica |
| --- | --- |
| Lectura de DAG | Sin consultas a bases de datos ni llamadas HTTP en el nivel superior |
| Secretos | Nunca en código ni en `repo_url`; usa conexiones o un *secrets backend* |
| Registros | Almacenamiento remoto con retención y enmascarado de contraseñas |
| Concurrencia | Protege sistemas frágiles (API o bases pequeñas) con un *pool* |
| Avisos de plazo | Usa `DeadlineAlert` y *callbacks* de fallo en lugar del antiguo SLA |
