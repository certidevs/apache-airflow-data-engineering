from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="brujula")
contar = "SELECT COUNT(*) FROM ventas WHERE dia = DATE '2025-03-10'"
print("antes:", hook.get_first(contar)[0])
try:
    with hook.get_conn() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("DELETE FROM ventas WHERE dia = DATE '2025-03-10'")
            cursor.execute(
                "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)",
                (99999, "2025-03-10", "Web", "Entregado", "mal"),
            )
except Exception as error:
    print("falla la inserción:", type(error).__name__)
print("después:", hook.get_first(contar)[0])
