"""Práctica 1 (Módulo 9): enmascara valores sensibles en los registros.

Enunciado:
Usa `airflow.sdk.execution_time.secrets_masker.mask_secret` (o la función de
enmascarado de Airflow disponible en `airflow._shared.secrets_masker`) para que
una clave no aparezca en claro al redactar un mensaje de registro. Completa
`enmascarar_mensaje(clave, mensaje)` para registrar la clave en el enmascarador
y devolver el mensaje redactado con `redact(...)`.

Ejecuta:
    uv run python 09-seguridad-produccion/practicas/practica_1.py
"""

try:
    from airflow.sdk.execution_time.secrets_masker import mask_secret, redact
except ImportError:
    from airflow.utils.log.secrets_masker import mask_secret, redact  # type: ignore[no-redef]


def enmascarar_mensaje(clave: str, mensaje: str) -> str:
    # TODO: llama a mask_secret(clave) y devuelve redact(mensaje)
    _ = (mask_secret, redact, clave)
    return mensaje


if __name__ == "__main__":
    secreto = "brujula-clave-muy-secreta-999"
    salida = enmascarar_mensaje(secreto, f"Conectando con token={secreto}")
    assert secreto not in salida, (
        f"El secreto apareció en claro en la salida: {salida!r}"
    )
    assert "***" in salida, f"Se esperaba ver '***' en lugar del secreto: {salida!r}"
    print("OK: secreto enmascarado correctamente en el mensaje.")
