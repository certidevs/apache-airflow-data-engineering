"""Práctica 2 (Módulo 2): construye una conexión válida a partir de una URI.

Enunciado:
La tarea de almacén espera una conexión llamada `almacen_brujula` de tipo
`postgres`, apuntando a `db.interno`, puerto `5433`, base `inventario`, usuario
`lector` y contraseña `clave_demo`. Rellena la variable `URI` en formato de
Airflow para que `Connection.from_uri(...)` parsee todos los campos.

Ejecuta:
    uv run python 02-instalacion-entorno/practicas/practica_2.py
"""

from airflow.sdk import Connection

URI = ""  # TODO: escribe la URI completa de la conexión PostgreSQL


if __name__ == "__main__":
    assert URI, "Rellena la variable URI antes de ejecutar."
    conn = Connection.from_uri(URI, conn_id="almacen_brujula")
    assert conn.conn_type == "postgres", f"Tipo inesperado: {conn.conn_type}"
    assert conn.host == "db.interno", f"Host inesperado: {conn.host}"
    assert conn.port == 5433, f"Puerto inesperado: {conn.port}"
    assert conn.schema == "inventario", f"Base de datos inesperada: {conn.schema}"
    assert conn.login == "lector", f"Usuario inesperado: {conn.login}"
    assert conn.password == "clave_demo", "Contraseña incorrecta."
    print("OK: conexión almacen_brujula válida.")
