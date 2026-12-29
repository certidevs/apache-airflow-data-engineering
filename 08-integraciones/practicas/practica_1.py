"""Práctica 1 (Módulo 8): copia un fichero usando ObjectStoragePath.

Enunciado:
Usa `airflow.sdk.ObjectStoragePath` (funciona igual en disco local que en S3)
para leer `origen` y escribir exactamente su contenido en `destino`.

Ejecuta:
    uv run python 08-integraciones/practicas/practica_1.py
"""

import tempfile
from pathlib import Path

from airflow.sdk import ObjectStoragePath


def copiar_con_storage(origen_uri: str, destino_uri: str) -> int:
    origen = ObjectStoragePath(origen_uri)
    destino = ObjectStoragePath(destino_uri)
    # TODO: lee el contenido de origen y escríbelo en destino; devuelve los bytes copiados
    _ = (origen, destino)
    return 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "pedidos.csv"
        dst = Path(td) / "copia.csv"
        texto = "pedido_id,canal\n1,web\n2,app\n"
        src.write_text(texto, encoding="utf-8")
        escritos = copiar_con_storage(f"file://{src}", f"file://{dst}")
        assert dst.exists(), "El fichero de destino no se ha creado."
        assert dst.read_text(encoding="utf-8") == texto, "El contenido copiado no coincide."
        assert escritos == len(texto.encode("utf-8")), "Devuelve el número de bytes copiados."
    print("OK: copia completada con ObjectStoragePath.")
