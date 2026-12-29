"""Deja una lección lista para seguirla en el proyecto de Airflow.

Uso, desde la carpeta del repositorio:

    uv run python preparar.py 03-dags/04-scheduling

Copia los ficheros de la lección a datos/brujula-apache-airflow, la carpeta que
tiene compose.yaml y en la que se escriben las órdenes. Al preparar otra lección
se quitan los de la anterior. Lo que hayas cambiado tú no se pierde: se guarda al
lado, con el final .tuyo.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PROYECTO = RAIZ / "datos" / "brujula-apache-airflow"
ANOTADO = RAIZ / "datos" / ".leccion.json"
NO_SE_COPIA = {"README.md", "ordenes.sh"}
CACHES = {"__pycache__", ".pytest_cache", ".ruff_cache", ".venv"}

# Las carpetas del proyecto no se quitan aunque se queden vacías
BASE = {"dags", "plugins", "trabajo", "datos", "postgres"}

# Estas lecciones no usan el proyecto de Brújula
APARTE = {
    "02-instalacion-entorno/02-instalacion-pip": "una carpeta tuya, fuera de este repositorio",
    "09-seguridad-produccion/09-helm-kubernetes": "la carpeta de la lección",
    "10-cicd-testing/05-astro-cli": "datos",
    "10-cicd-testing/06-servicios-gestionados": "cualquier carpeta",
}


def huella(fichero: Path) -> str:
    return hashlib.sha256(fichero.read_bytes()).hexdigest()


def lecciones() -> list[str]:
    return sorted(str(p.parent.relative_to(RAIZ).as_posix()) for p in RAIZ.glob("[0-9]*/[0-9]*/ordenes.sh"))


def ficheros(leccion: Path) -> list[Path]:
    """Lo que la lección pone en el proyecto, con su ruta dentro de él."""
    todos = (p for p in sorted(leccion.rglob("*")) if p.is_file() and p.suffix != ".pyc")
    rutas = (p.relative_to(leccion) for p in todos)
    return [r for r in rutas if str(r) not in NO_SE_COPIA and not CACHES & set(r.parts)]


def guardar_tuyo(fichero: Path) -> Path:
    """Aparta un fichero cambiado por el alumno sin pisar otro que ya apartara antes."""
    destino, n = fichero.with_name(f"{fichero.name}.tuyo"), 2
    while destino.exists():
        destino, n = fichero.with_name(f"{fichero.name}.tuyo-{n}"), n + 1
    return fichero.replace(destino)


def retirar_anterior() -> list[Path]:
    """Quita lo que puso la lección anterior y devuelve lo que has cambiado tú, ya apartado."""
    if not ANOTADO.exists():
        return []
    apartados = []
    for ruta, antes in json.loads(ANOTADO.read_text(encoding="utf-8")).items():
        fichero = PROYECTO / ruta
        if not fichero.is_file():
            continue
        if huella(fichero) == antes:
            fichero.unlink()
        else:
            apartados.append(guardar_tuyo(fichero))
        for carpeta in fichero.parents:
            if carpeta == PROYECTO or carpeta.relative_to(PROYECTO).as_posix() in BASE or any(carpeta.iterdir()):
                break
            carpeta.rmdir()
    ANOTADO.unlink()
    return apartados


def preparar(leccion: str) -> tuple[list[Path], list[Path]]:
    """Copia la lección al proyecto. Devuelve lo copiado y lo tuyo que se ha apartado."""
    origen, apartados = RAIZ / leccion, retirar_anterior()
    copiados = ficheros(origen)
    for ruta in copiados:
        destino = PROYECTO / ruta
        if destino.is_file() and huella(destino) != huella(origen / ruta):
            apartados.append(guardar_tuyo(destino))
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(origen / ruta, destino)
    ANOTADO.write_text(json.dumps({r.as_posix(): huella(PROYECTO / r) for r in copiados}, indent=2), encoding="utf-8")
    return copiados, apartados


def main(argumentos: list[str]) -> int:
    hay = lecciones()
    pedida = Path(argumentos[0]).as_posix().strip("/") if len(argumentos) == 1 else ""
    if pedida not in hay:
        print(f"No existe la lección {pedida!r}." if pedida else "Di qué lección quieres preparar.")
        print("Uso: uv run python preparar.py <lección>\n\nLecciones:")
        print("\n".join(f"  {nombre}" for nombre in hay))
        return 1
    if pedida in APARTE:
        print(f"Esta lección no usa el proyecto de Brújula. Sigue {pedida}/ordenes.sh desde {APARTE[pedida]}.")
        return 0
    if not (PROYECTO / "compose.yaml").exists():
        subprocess.run([sys.executable, str(RAIZ / "datos" / "descargar.py")], check=True)
    copiados, apartados = preparar(pedida)
    print("Copiado a datos/brujula-apache-airflow:" if copiados else "Esta lección no trae ficheros que copiar.")
    print("".join(f"  {ruta.as_posix()}\n" for ruta in copiados), end="")
    if apartados:
        print("Habías cambiado estos ficheros. Tu versión queda guardada en:")
        print("".join(f"  {fichero.relative_to(PROYECTO).as_posix()}\n" for fichero in apartados), end="")
    print(f"\nSigue las órdenes de {pedida}/ordenes.sh desde esa carpeta:\n  cd datos/brujula-apache-airflow")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
