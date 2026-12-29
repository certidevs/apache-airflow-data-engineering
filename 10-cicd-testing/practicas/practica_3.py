"""Práctica 3 (Módulo 10): valida una configuración JSON de DAG bundles.

Enunciado:
La función `validar_bundle_git(config)` recibe un diccionario con la
configuración de un `GitDagBundle` y debe rechazar con `ValueError`:
  - Una `repo_url` que incruste usuario o token (`user:pass@` o `token@`).
  - Un `refresh_interval` menor o igual que cero.
  - La falta de `tracking_ref`.

Ejecuta:
    uv run python 10-cicd-testing/practicas/practica_3.py
"""

from urllib.parse import urlsplit


def validar_bundle_git(config: dict) -> None:
    # TODO: valida repo_url sin credenciales, refresh_interval > 0 y tracking_ref no vacío
    _ = urlsplit
    pass


if __name__ == "__main__":
    validar_bundle_git({
        "repo_url": "https://github.com/ejemplo/dags.git",
        "tracking_ref": "main",
        "refresh_interval": 60,
    })
    invalidos = [
        ("token en URL", {"repo_url": "https://usuario:secreto@github.com/ejemplo/dags.git", "tracking_ref": "main", "refresh_interval": 60}),
        ("intervalo cero", {"repo_url": "https://github.com/ejemplo/dags.git", "tracking_ref": "main", "refresh_interval": 0}),
        ("sin rama", {"repo_url": "https://github.com/ejemplo/dags.git", "tracking_ref": "", "refresh_interval": 60}),
    ]
    for nombre, cfg in invalidos:
        try:
            validar_bundle_git(cfg)
        except ValueError:
            continue
        raise AssertionError(f"El caso '{nombre}' debía lanzar ValueError.")
    print("OK: validación de GitDagBundle correcta.")
