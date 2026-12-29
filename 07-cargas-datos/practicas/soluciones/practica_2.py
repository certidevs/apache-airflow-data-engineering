"""Solución de la práctica 2 (Módulo 7)."""

from decimal import Decimal


def validar_lote(filas: list[dict[str, str]]) -> None:
    if not filas:
        raise ValueError("El lote está vacío.")
    vistos: set[str] = set()
    for fila in filas:
        pid = fila["pedido_id"]
        if pid in vistos:
            raise ValueError(f"Pedido duplicado: {pid}")
        vistos.add(pid)
        if Decimal(fila["importe"]) < 0:
            raise ValueError(f"Importe negativo en pedido {pid}: {fila['importe']}")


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
    print("OK: puerta de calidad rechaza lotes vacíos, duplicados y negativos.")
