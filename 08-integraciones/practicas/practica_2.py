"""Práctica 2 (Módulo 8): protege una API externa con pool y reintentos.

Enunciado:
Configura `crear_tarea_api()` para devolver un `HttpOperator` que:
  - Use `http_conn_id="api_catalogo"` y `endpoint="/productos"`.
  - Use el *pool* `"limite_api"` para no saturar el servidor externo.
  - Tenga `retries=3`.
  - Filtre solo respuestas HTTP `200` con `response_check`.

Ejecuta:
    uv run python 08-integraciones/practicas/practica_2.py
"""

from airflow.providers.http.operators.http import HttpOperator


def crear_tarea_api() -> HttpOperator:
    # TODO: configura pool, retries y response_check
    return HttpOperator(
        task_id="leer_catalogo",
        http_conn_id="api_catalogo",
        endpoint="/productos",
        method="GET",
    )


if __name__ == "__main__":
    op = crear_tarea_api()
    assert op.pool == "limite_api", f"Se esperaba pool='limite_api', recibido: {op.pool!r}"
    assert op.retries == 3, f"Se esperaban retries=3, recibidos: {op.retries}"
    assert callable(op.response_check), "Define response_check para validar el código HTTP 200."

    class Respuesta:
        def __init__(self, status_code: int):
            self.status_code = status_code

    assert op.response_check(Respuesta(200)) is True, "response_check debe aceptar HTTP 200."
    assert op.response_check(Respuesta(503)) is False, "response_check debe rechazar HTTP 503."
    print("OK: HttpOperator protegido con pool, reintentos y response_check.")
