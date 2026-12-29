"""Práctica 2 (Módulo 5): consulta SQL parametrizada sin inyección.

Enunciado:
La función `consulta_canal(canal)` construye un `SQLExecuteQueryOperator`
interpolando el valor directamente en la cadena SQL. Cámbialo para usar un
marcador `%s` y pasar el valor en `parameters=(canal,)`.

Ejecuta:
    uv run python 05-operadores/practicas/practica_2.py
"""

from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


def consulta_canal(canal: str) -> SQLExecuteQueryOperator:
    # TODO: sustituye la f-string por una consulta parametrizada con %s y parameters=(canal,)
    return SQLExecuteQueryOperator(
        task_id="contar_canal",
        conn_id="brujula",
        sql=f"SELECT count(*) FROM ventas WHERE canal = '{canal}'",
    )


if __name__ == "__main__":
    peligroso = "web' OR '1'='1"
    op = consulta_canal(peligroso)
    assert peligroso not in op.sql, "No interpoles valores del usuario en la cadena SQL."
    assert "%s" in op.sql, "Usa el marcador %s en la consulta SQL."
    assert op.parameters == (peligroso,), (
        f"Pasa el valor mediante parameters=({peligroso!r},). Recibido: {op.parameters!r}"
    )
    print("OK: consulta SQL protegida con parámetros.")
