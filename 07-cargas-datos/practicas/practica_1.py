"""Práctica 1 (Módulo 7): convierte una carga duplicable en idempotente.

Enunciado:
La función `cargar_dia(conn, dia, filas)` inserta los pedidos de un día en la
tabla `ventas_diarias`. Si se ejecuta dos veces para el mismo día, duplica las
filas. Haz que sea idempotente borrando primero ese día dentro de la misma
transacción (sin tocar otros días).

Ejecuta:
    uv run python 07-cargas-datos/practicas/practica_1.py
"""

import sqlite3


def cargar_dia(conn: sqlite3.Connection, dia: str, filas: list[tuple[int, str, float]]) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS ventas_diarias (
            pedido_id INTEGER NOT NULL,
            dia TEXT NOT NULL,
            importe REAL NOT NULL
        )
        """
    )
    # TODO: borra el día dentro de la transacción antes de volver a insertar
    with conn:
        conn.executemany(
            "INSERT INTO ventas_diarias (pedido_id, dia, importe) VALUES (?, ?, ?)",
            filas,
        )


if __name__ == "__main__":
    conexion = sqlite3.connect(":memory:")
    dia_10 = [(1, "2025-03-10", 50.0), (2, "2025-03-10", 75.5)]
    dia_11 = [(3, "2025-03-11", 40.0)]
    cargar_dia(conexion, "2025-03-10", dia_10)
    cargar_dia(conexion, "2025-03-11", dia_11)
    cargar_dia(conexion, "2025-03-10", dia_10)  # repetición del día 10

    n10 = conexion.execute("SELECT count(*) FROM ventas_diarias WHERE dia = ?", ("2025-03-10",)).fetchone()[0]
    n11 = conexion.execute("SELECT count(*) FROM ventas_diarias WHERE dia = ?", ("2025-03-11",)).fetchone()[0]
    assert n10 == 2, f"Al recargar el día 10 deberían quedar 2 filas, hay {n10}."
    assert n11 == 1, f"La recarga del día 10 no debe borrar el día 11 (hay {n11} filas)."
    print("OK: carga diaria idempotente verificada.")
