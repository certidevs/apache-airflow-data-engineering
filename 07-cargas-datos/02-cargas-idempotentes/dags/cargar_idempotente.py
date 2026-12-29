"""El 10 de marzo, de varias formas: solo insertar, reemplazar y con clave."""
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

from pedidos_del_dia import filas_del_dia

INSERTAR = "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s)"
ACTUALIZAR = """
    INSERT INTO ventas_clave VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (pedido_id) DO UPDATE SET
        dia = EXCLUDED.dia, canal = EXCLUDED.canal,
        estado = EXCLUDED.estado, importe = EXCLUDED.importe
"""


def brujula() -> PostgresHook:
    return PostgresHook(postgres_conn_id="brujula")


def guardar(sql: str, filas: list[tuple]):
    with brujula().get_conn() as conn, conn.cursor() as cur:
        cur.executemany(sql, filas)


@dag(schedule=None, tags=["brujula"])
def cargar_idempotente():
    @task
    def crear_tablas():
        columnas = "dia date, canal text, estado text, importe numeric(10, 2)"
        brujula().run([
            f"CREATE TABLE IF NOT EXISTS ventas (pedido_id integer, {columnas})",
            f"CREATE TABLE IF NOT EXISTS ventas_clave "
            f"(pedido_id integer PRIMARY KEY, {columnas})",
        ])

    @task
    def insertar(dia: str):
        guardar(INSERTAR, filas_del_dia(dia))

    @task
    def reemplazar_dia(dia: str):
        with brujula().get_conn() as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM ventas WHERE dia = %s", (dia,))
            cur.executemany(INSERTAR, filas_del_dia(dia))

    @task
    def reemplazar_en_dos_pasos(dia: str):
        brujula().run("DELETE FROM ventas WHERE dia = %s", parameters=(dia,))
        raise RuntimeError("Corte simulado entre el borrado y la inserción")

    @task
    def cargar_con_clave(dia: str):
        guardar(ACTUALIZAR, filas_del_dia(dia))

    @task
    def cargar_con_clave_sin_uno(dia: str):
        guardar(ACTUALIZAR, filas_del_dia(dia)[:8])

    crear_tablas()
    insertar("{{ ds }}")
    reemplazar_dia("{{ ds }}")
    reemplazar_en_dos_pasos("{{ ds }}")
    cargar_con_clave("{{ ds }}")
    cargar_con_clave_sin_uno("{{ ds }}")


cargar_idempotente()
