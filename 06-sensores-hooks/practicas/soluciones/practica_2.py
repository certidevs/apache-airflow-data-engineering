"""Solución de la práctica 2 (Módulo 6)."""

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
        fichero = Path(self.ruta)
        return fichero.is_file() and fichero.stat().st_size >= self.min_bytes


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "datos.csv"
        s = FicheroConMinimoSensor(task_id="s", ruta=str(p), min_bytes=10)
        assert s.poke(context={}) is False
        p.write_text("corto", encoding="utf-8")
        assert s.poke(context={}) is False
        p.write_text("contenido suficientemente largo", encoding="utf-8")
        assert s.poke(context={}) is True
    print("OK: FicheroConMinimoSensor devuelve True solo cuando el fichero está listo.")
