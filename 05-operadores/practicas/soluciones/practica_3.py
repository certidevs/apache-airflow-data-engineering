"""Solución de la práctica 3 (Módulo 5)."""

import csv
import tempfile
from pathlib import Path

from airflow.sdk import BaseOperator


class ContarLineasCsvOperator(BaseOperator):
    template_fields = ("ruta",)

    def __init__(self, *, ruta: str, min_filas: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta
        self.min_filas = min_filas

    def execute(self, context) -> int:
        with Path(self.ruta).open(encoding="utf-8", newline="") as f:
            total = sum(1 for _ in csv.DictReader(f))
        if total < self.min_filas:
            raise ValueError(f"Se esperaban al menos {self.min_filas} filas y hay {total}.")
        return total


if __name__ == "__main__":
    assert "ruta" in ContarLineasCsvOperator.template_fields
    with tempfile.TemporaryDirectory() as td:
        fichero = Path(td) / "muestra.csv"
        fichero.write_text("id,canal\n1,web\n2,app\n3,tienda\n", encoding="utf-8")
        op = ContarLineasCsvOperator(task_id="contar", ruta=str(fichero), min_filas=2)
        assert op.execute(context={}) == 3
        fallo = ContarLineasCsvOperator(task_id="contar_fail", ruta=str(fichero), min_filas=5)
        try:
            fallo.execute(context={})
        except ValueError:
            pass
        else:
            raise AssertionError("Debía lanzar ValueError.")
    print("OK: ContarLineasCsvOperator funciona correctamente.")
