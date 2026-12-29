# Chuleta: operadores y `BaseOperator`

## Operadores habituales

| Operador | Módulo de importación | Uso principal |
| --- | --- | --- |
| `BashOperator` | `airflow.providers.standard.operators.bash` | Ejecutar un script o programa del sistema |
| `PythonOperator` | `airflow.providers.standard.operators.python` | Ejecutar una función de Python |
| `SQLExecuteQueryOperator` | `airflow.providers.common.sql.operators.sql` | Ejecutar SQL parametrizado contra cualquier conexión compatible |
| `BaseOperator` | `airflow.sdk` | Clase base para crear operadores reutilizables |

## Detalles que evitan fallos

| Fallo típico | Cómo evitarlo |
| --- | --- |
| `TemplateNotFound` en `BashOperator` al pasar `script.sh` | Añade un espacio al final (`"script.sh "`) o usa `template_searchpath` |
| Inyección SQL al interpolar cadenas | Usa `parameters=(...)` en lugar de f-strings o Jinja para datos |
| `PostgresOperator` no existe | Sustituye por `SQLExecuteQueryOperator` con `conn_id=` |
| No se renderiza Jinja en un campo propio | Declara el nombre del atributo en `template_fields = ("ruta",)` |
| Falta la salida en XCom | En un operador propio, devuelve el valor desde `execute(self, context)` |
