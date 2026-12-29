# Cliente de la API pública de Airflow

Envoltorio pequeño sobre `requests` para consultar DAG, listar *bundles*,
lanzar ejecuciones y consultar su estado contra `/api/v2`. Incluye caché y
renovación automática del *token* ante un `401`, reintentos exponenciales ante
`429`/`5xx` y registro con `logging`.

- `cliente.py`: implementación lista para reutilizar.
- `test_cliente.py`: pruebas con una sesión falsa, sin red ni Airflow en marcha.
