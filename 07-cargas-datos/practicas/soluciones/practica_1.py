"""Solución de la práctica 1 (Módulo 7)."""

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
    with conn:
        conn.execute("DELETE FROM ventas_diarias WHERE dia = ?", (dia,))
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
    cargar_dia(conexion, "2025-03-10", dia_10)

    n10 = conexion.execute("SELECT count(*) FROM ventas_diarias WHERE dia = ?", ("2025-03-10",)).fetchone()[0]
    n11 = conexion.execute("SELECT count(*) FROM ventas_diarias WHERE dia = ?", ("2025-03-11",)).fetchone()[0]
    assert n10 == 2
    assert n11 == 1
    print("OK: carga diaria idempotente verificada.")
