"""Solución de la práctica 2 (Módulo 2)."""

from airflow.sdk import Connection

URI = "postgresql://lector:clave_demo@db.interno:5433/inventario"


if __name__ == "__main__":
    conn = Connection.from_uri(URI, conn_id="almacen_brujula")
    assert conn.conn_type == "postgres"
    assert conn.host == "db.interno"
    assert conn.port == 5433
    assert conn.schema == "inventario"
    assert conn.login == "lector"
    assert conn.password == "clave_demo"
    print("OK: conexión almacen_brujula válida.")
