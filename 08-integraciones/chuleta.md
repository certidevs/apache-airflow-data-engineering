# Chuleta: integraciones habituales

| Integración | Pieza principal en Airflow | Qué conviene cuidar |
| --- | --- | --- |
| Almacenamiento local o S3 | `ObjectStoragePath` | Usar la misma interfaz cambiando solo la URI y el `conn_id` |
| API REST | `HttpOperator` / `HttpHook` | Controlar concurrencia con un *pool* y reintentar ante `429` o `5xx` |
| dbt | Cosmos o `BashOperator` | No mezclar credenciales en `profiles.yml`; usar conexiones |
| Apache Spark | `SparkSubmitOperator` o Spark Connect | El cálculo ocurre fuera del *worker* de Airflow |
| Eventos externos (Kafka) | `Trigger` / proveedor de Kafka | Procesamiento idempotente ante mensajes repetidos |
| Contenedores aislados | `KubernetesPodOperator` | Fijar imagen, límites de memoria y pasar secretos por `Secret` |
