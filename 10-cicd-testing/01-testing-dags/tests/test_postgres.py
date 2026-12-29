import os
import sys
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "dags"))

from carga_ventas import cargar_en_postgres, leer_ventas_dia

DATOS = Path(os.environ.get("BRUJULA_DATOS", RAIZ / "datos"))
URI = os.environ.get(
    "AIRFLOW_CONN_BRUJULA",
    "postgresql://brujula:cumbre_local@127.0.0.1:5432/brujula",
)


def test_cargar_dos_veces_deja_mismas_filas():
    """Requiere PostgreSQL en marcha (por ejemplo, docker compose up -d postgres --wait)."""
    filas = leer_ventas_dia("2025-03-10", DATOS)
    with patch.dict("os.environ", {"AIRFLOW_CONN_BRUJULA": URI}):
        from airflow.providers.postgres.hooks.postgres import PostgresHook

        cargar_en_postgres(filas, "2025-03-10")
        cargar_en_postgres(filas, "2025-03-10")

        hook = PostgresHook(postgres_conn_id="brujula")
        total, suma = hook.get_first(
            "SELECT count(*), sum(importe) FROM ventas WHERE dia = %s",
            parameters=("2025-03-10",),
        )
    assert total == 9
    assert suma == Decimal("801.76")
