"""Práctica 2 (Módulo 6): escribe un sensor propio con BaseSensorOperator.

Enunciado:
Completa `FicheroConMinimoSensor.poke(self, context)` para que devuelva `True`
solo si el fichero existe y tiene al menos `self.min_bytes` bytes.

Ejecuta:
    uv run python 06-sensores-hooks/practicas/practica_2.py
"""

import tempfile
from pathlib import Path

from airflow.sdk import BaseSensorOperator


class FicheroConMinimoSensor(BaseSensorOperator):
    template_fields = ("ruta",)

    def __init__(self, *, ruta: str, min_bytes: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta
        self.min_bytes = min_bytes

    def poke(self, context) -> bool:
        # TODO: comprueba que la ruta existe y su tamaño es >= self.min_bytes
        return False


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "datos.csv"
        s = FicheroConMinimoSensor(task_id="s", ruta=str(p), min_bytes=10)
        assert s.poke(context={}) is False, "Sin fichero debe devolver False."
        p.write_text("corto", encoding="utf-8")
        assert s.poke(context={}) is False, "Con menos bytes de los pedidos debe devolver False."
        p.write_text("contenido suficientemente largo", encoding="utf-8")
        assert s.poke(context={}) is True, "Con al menos min_bytes debe devolver True."
    print("OK: FicheroConMinimoSensor devuelve True solo cuando el fichero está listo.")
