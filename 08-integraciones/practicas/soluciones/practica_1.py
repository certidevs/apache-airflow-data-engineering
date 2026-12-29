"""Solución de la práctica 1 (Módulo 8)."""

import tempfile
from pathlib import Path

from airflow.sdk import ObjectStoragePath


def copiar_con_storage(origen_uri: str, destino_uri: str) -> int:
    origen = ObjectStoragePath(origen_uri)
    destino = ObjectStoragePath(destino_uri)
    datos = origen.read_bytes()
    destino.write_bytes(datos)
    return len(datos)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "pedidos.csv"
        dst = Path(td) / "copia.csv"
        texto = "pedido_id,canal\n1,web\n2,app\n"
        src.write_text(texto, encoding="utf-8")
        escritos = copiar_con_storage(f"file://{src}", f"file://{dst}")
        assert dst.exists()
        assert dst.read_text(encoding="utf-8") == texto
        assert escritos == len(texto.encode("utf-8"))
    print("OK: copia completada con ObjectStoragePath.")
