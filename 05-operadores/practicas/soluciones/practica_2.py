"""Solución de la práctica 2 (Módulo 5)."""

from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


def consulta_canal(canal: str) -> SQLExecuteQueryOperator:
    return SQLExecuteQueryOperator(
        task_id="contar_canal",
        conn_id="brujula",
        sql="SELECT count(*) FROM ventas WHERE canal = %s",
        parameters=(canal,),
    )


if __name__ == "__main__":
    peligroso = "web' OR '1'='1"
    op = consulta_canal(peligroso)
    assert peligroso not in op.sql
    assert "%s" in op.sql
    assert op.parameters == (peligroso,)
    print("OK: consulta SQL protegida con parámetros.")
