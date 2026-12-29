import os
import sys
from decimal import Decimal
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "dags"))

DATOS = Path(os.environ.get("BRUJULA_DATOS", RAIZ / "datos"))

from carga_ventas import (
    ControlFilasOperator,
    calcular_importe,
    contar_ventas_guardadas,
    leer_ventas_dia,
)


def test_calcular_importe():
    lineas = [
        {"unidades": "2", "precio": "22.50", "descuento": "0.10"},
    ]
    assert calcular_importe(lineas) == Decimal("40.50")
    dos_medios_centimos = [
        {"unidades": "1", "precio": "0.005", "descuento": "0"},
        {"unidades": "1", "precio": "0.005", "descuento": "0"},
    ]
    assert calcular_importe(dos_medios_centimos) == Decimal("0.01")


def test_leer_ventas_dia_10_marzo():
    filas = leer_ventas_dia("2025-03-10", DATOS)
    assert len(filas) == 9
    assert sum(f["importe"] for f in filas) == Decimal("801.76")


def test_contar_ventas_sin_bd():
    hook_falso = MagicMock()
    hook_falso.get_first.return_value = (9,)
    with patch("carga_ventas.PostgresHook", return_value=hook_falso):
        assert contar_ventas_guardadas("2025-03-10") == 9
    hook_falso.get_first.assert_called_once()


def test_operador_control_filas():
    op = ControlFilasOperator(task_id="control", filas=9, min_filas=1)
    assert op.execute(context={}) == 9

    vacio = ControlFilasOperator(task_id="vacio", filas=0, min_filas=1)
    with pytest.raises(ValueError, match="al menos 1"):
        vacio.execute(context={})
