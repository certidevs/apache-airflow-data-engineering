from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="brujula")
contar = "SELECT COUNT(*) FROM ventas WHERE dia = DATE '2025-03-10'"
print("antes:", hook.get_first(contar)[0])
hook.run("DELETE FROM ventas WHERE dia = DATE '2025-03-10'")
try:
    hook.insert_rows(
        table="ventas",
        rows=[(99999, "2025-03-10", "Web", "Entregado", "mal")],
        target_fields=["pedido_id", "dia", "canal", "estado", "importe"],
    )
except Exception as error:
    print("falla la inserción:", type(error).__name__)
print("después:", hook.get_first(contar)[0])
