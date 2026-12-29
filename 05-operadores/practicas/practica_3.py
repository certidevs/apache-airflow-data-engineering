"""Práctica 3 (Módulo 5): operador propio con template_fields.

Enunciado:
Completa `ContarLineasCsvOperator` (subclase de `BaseOperator`) para que:
  - Declare `template_fields = ("ruta",)`.
  - En `execute(self, context)`, cuente las filas de datos (sin cabecera) del
    CSV indicado en `self.ruta` y devuelva ese entero.
  - Lance `ValueError` si hay menos de `self.min_filas` filas.

Ejecuta:
    uv run python 05-operadores/practicas/practica_3.py
"""

import csv
import tempfile
from pathlib import Path

from airflow.sdk import BaseOperator


class ContarLineasCsvOperator(BaseOperator):
    # TODO: añade template_fields = ("ruta",)

    def __init__(self, *, ruta: str, min_filas: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta
        self.min_filas = min_filas

    def execute(self, context) -> int:
        # TODO: lee el CSV en self.ruta, cuenta las filas y valida min_filas
        raise NotImplementedError("Completa execute()")


if __name__ == "__main__":
    assert "ruta" in getattr(ContarLineasCsvOperator, "template_fields", ()), (
        "Declara template_fields = ('ruta',) para permitir plantillas Jinja."
    )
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
            raise AssertionError("Debía lanzar ValueError cuando hay menos filas que min_filas.")
    print("OK: ContarLineasCsvOperator funciona correctamente.")
