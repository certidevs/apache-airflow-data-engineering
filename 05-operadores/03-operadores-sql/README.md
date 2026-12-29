# Operadores SQL en Apache Airflow

Crear y consultar una tabla de la tienda con SQLExecuteQueryOperator, con el SQL en ficheros de dags/sql/ y los valores en parameters. Saber qué queda hecho cuando una tarea con varias sentencias falla a mitad, y reconocer el error de una conexión mal escrita.

- `dags/parte_sql.py`
- `dags/prueba_conn.py`
- `dags/prueba_sql.py`
- `dags/sql/consultar_malicioso.sql`
- `dags/sql/consultar_ventas.sql`
- `dags/sql/crear_ventas.sql`
- `dags/sql/dos_sentencias.sql`
- `dags/sql/insertar_malicioso.sql`
- `dags/sql/insertar_ventas.sql`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 05-operadores/03-operadores-sql
```
