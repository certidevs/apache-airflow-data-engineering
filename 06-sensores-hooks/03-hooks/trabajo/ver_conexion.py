from airflow.sdk import BaseHook

conexion = BaseHook.get_connection("brujula")
print(conexion.conn_type, conexion.host, conexion.port, conexion.schema, conexion.login)
