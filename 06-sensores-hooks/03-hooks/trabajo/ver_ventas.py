from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="brujula")
consulta = (
    "SELECT canal, COUNT(*) AS pedidos, SUM(importe) AS importe FROM ventas "
    "WHERE dia = DATE '2025-03-10' GROUP BY canal ORDER BY canal"
)
print(hook.get_df(consulta))
print(hook.get_df(consulta, df_type="polars"))
