"""Descarga el proyecto y los datos de Brújula y los deja en esta carpeta.

Uso, desde la carpeta del repositorio:

    uv run python datos/descargar.py

Baja brujula-apache-airflow.zip, lo descomprime y copia el proyecto de partida
(compose.yaml, postgres/, dags/parte_diario.py y los CSV de datos/) junto a este
fichero. Si los ficheros ya están presentes, no vuelve a bajar nada.
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/f0c6469d1dd1a00c/brujula-apache-airflow.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "brujula-apache-airflow.zip"
DESTINO = AQUI / "brujula-apache-airflow"
ESPERADOS = [
    "compose.yaml",
    "dags/parte_diario.py",
    "postgres/brujula.sql",
    "datos/pedidos.csv",
    "datos/lineas_pedido.csv",
    "datos/productos.csv",
    "datos/canales/app.csv",
    "datos/canales/tienda.csv",
    "datos/canales/web.csv",
    "datos/rotos/pedidos-2025-03-10.csv",
    "datos/rotos/tienda.csv",
]


def faltantes() -> list[str]:
    return [ruta for ruta in ESPERADOS if not (DESTINO / ruta).exists()]


def descargar() -> None:
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando brujula-apache-airflow.zip...")
    with urllib.request.urlopen(URL, timeout=60) as respuesta, ZIP.open("wb") as salida:
        shutil.copyfileobj(respuesta, salida)


def descomprimir() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        with zipfile.ZipFile(ZIP) as archivo:
            archivo.extractall(temporal)
        origen = Path(temporal) / "brujula-apache-airflow"
        if not origen.is_dir():
            sys.exit("El archivo zip no contiene la carpeta brujula-apache-airflow: revisa la descarga.")
        if DESTINO.exists():
            shutil.rmtree(DESTINO)
        shutil.copytree(origen, DESTINO)
        # También se dejan los CSV directos en datos/ para las prácticas locales
        for nombre in ("pedidos.csv", "lineas_pedido.csv", "productos.csv"):
            shutil.copyfile(DESTINO / "datos" / nombre, AQUI / nombre)
        for subcarpeta in ("canales", "rotos"):
            destino_sub = AQUI / subcarpeta
            if destino_sub.exists():
                shutil.rmtree(destino_sub)
            shutil.copytree(DESTINO / "datos" / subcarpeta, destino_sub)
        leeme = DESTINO / "LEEME.txt"
        if leeme.exists():
            shutil.copyfile(leeme, AQUI / "LEEME.txt")


def comprobar() -> None:
    faltan = faltantes()
    if faltan:
        sys.exit("Faltan ficheros tras descomprimir: " + ", ".join(faltan))
    print(f"Listo: {len(ESPERADOS)} ficheros preparados en {AQUI.name}/ y {DESTINO.relative_to(AQUI.parent)}/")


if __name__ == "__main__":
    if faltantes():
        descargar()
        descomprimir()
    else:
        print("Los datos y el proyecto base ya están descargados.")
    comprobar()
