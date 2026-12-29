"""Práctica 2 (Módulo 7): puerta de calidad antes de publicar.

Enunciado:
En `validar_lote(filas)` debes rechazar un lote vacío, un `pedido_id` repetido
o un importe negativo lanzando `ValueError` con un mensaje claro.

Ejecuta:
    uv run python 07-cargas-datos/practicas/practica_2.py
"""

from decimal import Decimal


def validar_lote(filas: list[dict[str, str]]) -> None:
    # TODO: comprueba lote no vacío, sin pedido_id duplicados y sin importes negativos
    pass


if __name__ == "__main__":
    validar_lote([{"pedido_id": "1", "importe": "25.00"}, {"pedido_id": "2", "importe": "10.50"}])
    for nombre, caso in [
        ("vacío", []),
        ("duplicado", [{"pedido_id": "1", "importe": "10.00"}, {"pedido_id": "1", "importe": "10.00"}]),
        ("negativo", [{"pedido_id": "1", "importe": "-5.00"}]),
    ]:
        try:
            validar_lote(caso)
        except ValueError:
            continue
        raise AssertionError(f"El caso '{nombre}' debía lanzar ValueError.")
    assert Decimal("1.00") > 0
    print("OK: puerta de calidad rechaza lotes vacíos, duplicados y negativos.")
