"""Solución de la práctica 1 (Módulo 9)."""

try:
    from airflow.sdk.execution_time.secrets_masker import mask_secret, redact
except ImportError:
    from airflow.utils.log.secrets_masker import mask_secret, redact  # type: ignore[no-redef]


def enmascarar_mensaje(clave: str, mensaje: str) -> str:
    mask_secret(clave)
    return redact(mensaje)


if __name__ == "__main__":
    secreto = "brujula-clave-muy-secreta-999"
    salida = enmascarar_mensaje(secreto, f"Conectando con token={secreto}")
    assert secreto not in salida
    assert "***" in salida
    print("OK: secreto enmascarado correctamente en el mensaje.")
