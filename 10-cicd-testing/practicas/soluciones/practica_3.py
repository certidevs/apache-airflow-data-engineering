"""Solución de la práctica 3 (Módulo 10)."""

from urllib.parse import urlsplit


def validar_bundle_git(config: dict) -> None:
    partes = urlsplit(str(config.get("repo_url", "")))
    if partes.username or partes.password:
        raise ValueError("No pongas credenciales en repo_url; usa git_conn_id.")
    if int(config.get("refresh_interval", 0)) <= 0:
        raise ValueError("refresh_interval debe ser mayor que cero.")
    if not str(config.get("tracking_ref", "")).strip():
        raise ValueError("tracking_ref no puede estar vacío.")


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
