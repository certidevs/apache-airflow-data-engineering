"""Solución de la práctica 2 (Módulo 8)."""

from airflow.providers.http.operators.http import HttpOperator


def crear_tarea_api() -> HttpOperator:
    return HttpOperator(
        task_id="leer_catalogo",
        http_conn_id="api_catalogo",
        endpoint="/productos",
        method="GET",
        pool="limite_api",
        retries=3,
        response_check=lambda resp: resp.status_code == 200,
    )


if __name__ == "__main__":
    op = crear_tarea_api()
    assert op.pool == "limite_api"
    assert op.retries == 3
    assert callable(op.response_check)

    class Respuesta:
        def __init__(self, status_code: int):
            self.status_code = status_code

    assert op.response_check(Respuesta(200)) is True
    assert op.response_check(Respuesta(503)) is False
    print("OK: HttpOperator protegido con pool, reintentos y response_check.")
