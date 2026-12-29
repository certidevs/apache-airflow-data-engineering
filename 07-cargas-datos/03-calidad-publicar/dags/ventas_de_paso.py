"""Del CSV de un día a la tabla de paso, y de la tabla de paso a ventas."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

DATOS = Path("/opt/airflow/datos")


def filas_del_dia(dia: str) -> list[tuple]:
    fichero = DATOS / "rotos" / f"pedidos-{dia}.csv"
    if not fichero.exists():
        fichero = DATOS / "pedidos.csv"
    importes = defaultdict(Decimal)
    with (DATOS / "lineas_pedido.csv").open(encoding="utf-8") as f:
        for linea in csv.DictReader(f):
            bruto = int(linea["unidades"]) * Decimal(linea["precio"])
            importes[linea["pedido_id"]] += bruto * (1 - Decimal(linea["descuento"]))
    with fichero.open(encoding="utf-8") as f:
        return [
            (int(p["pedido_id"]), p["cliente_id"] or None, dia, p["canal"] or None,
             p["estado"], importes[p["pedido_id"]].quantize(Decimal("0.01")))
            for p in csv.DictReader(f) if p["fecha"].startswith(dia)
        ]


def crear_tablas(hook):
    columnas = "dia date, canal text, estado text, importe numeric(10, 2)"
    hook.run([
        f"CREATE TABLE IF NOT EXISTS ventas_paso "
        f"(pedido_id integer, cliente_id integer, {columnas})",
        f"CREATE TABLE IF NOT EXISTS ventas (pedido_id integer, {columnas})",
    ])


def cargar_paso(hook, dia: str):
    with hook.get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM ventas_paso WHERE dia = %s", (dia,))
        cur.executemany(
            "INSERT INTO ventas_paso (pedido_id, cliente_id, dia, canal, estado, importe) "
            "VALUES (%s, %s, %s, %s, %s, %s)", filas_del_dia(dia))


def publicar(hook, dia: str):
    with hook.get_conn() as conn:
        conn.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
        conn.execute(
            "INSERT INTO ventas SELECT pedido_id, dia, canal, estado, importe "
            "FROM ventas_paso WHERE dia = %s", (dia,))
