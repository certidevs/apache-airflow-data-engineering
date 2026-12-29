from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pipeline_diario import calcular_resumen_dia, guardar_resumen, validar_resumen


def _crear_datos(carpeta: Path) -> None:
    (carpeta / "pedidos.csv").write_text(
        "pedido_id,fecha,canal,estado\n"
        "1,2025-03-10 09:00,web,pagado\n"
        "2,2025-03-10 10:00,app,pagado\n"
        "3,2025-03-11 11:00,tienda,pagado\n",
        encoding="utf-8",
    )
    (carpeta / "lineas_pedido.csv").write_text(
        "pedido_id,unidades,precio,descuento\n"
        "1,2,20.00,0.10\n"
        "2,1,15.00,0\n"
        "3,5,10.00,0\n",
        encoding="utf-8",
    )


def test_calcula_resumen_por_canal(tmp_path: Path):
    _crear_datos(tmp_path)
    assert calcular_resumen_dia("2025-03-10", tmp_path) == {"app": "15.00", "web": "36.00"}


def test_validar_rechaza_vacio_y_negativos():
    with pytest.raises(ValueError, match="vacío"):
        validar_resumen({})
    with pytest.raises(ValueError, match="negativo"):
        validar_resumen({"web": "-1.00"})


def test_guardar_resumen_es_idempotente(tmp_path: Path):
    datos = {"web": "36.00", "app": "15.00"}
    primera = guardar_resumen("2025-03-10", datos, tmp_path / "salida")
    segunda = guardar_resumen("2025-03-10", datos, tmp_path / "salida")
    assert primera == segunda
    with segunda.open(encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    assert filas == [
        {"dia": "2025-03-10", "canal": "app", "importe": "15.00"},
        {"dia": "2025-03-10", "canal": "web", "importe": "36.00"},
    ]
