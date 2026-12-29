"""Carga un día en una tabla de paso, lo revisa y solo entonces lo publica."""
import logging

from airflow.providers.common.sql.operators.sql import (
    SQLColumnCheckOperator,
    SQLTableCheckOperator,
)
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

import ventas_de_paso

SOLO_EL_DIA = "dia = '{{ ds }}'"


@dag(schedule=None, tags=["brujula"])
def cargar_con_revision():
    @task
    def cargar_paso(dia: str):
        hook = PostgresHook(postgres_conn_id="brujula")
        ventas_de_paso.crear_tablas(hook)
        ventas_de_paso.cargar_paso(hook, dia)

    revisar_columnas = SQLColumnCheckOperator(
        task_id="revisar_columnas",
        conn_id="brujula",
        table="ventas_paso",
        partition_clause=SOLO_EL_DIA,
        column_mapping={
            "cliente_id": {"null_check": {"equal_to": 0}},
            "canal": {"null_check": {"equal_to": 0}},
            "pedido_id": {"unique_check": {"equal_to": 0}},
        },
    )

    revisar_tabla = SQLTableCheckOperator(
        task_id="revisar_tabla",
        conn_id="brujula",
        table="ventas_paso",
        partition_clause=SOLO_EL_DIA,
        checks={"hay_pedidos": {"check_statement": "COUNT(*) > 0"}},
    )

    @task
    def avisar_pedido_caro(dia: str):
        hook = PostgresHook(postgres_conn_id="brujula")
        caro = hook.get_first(
            "SELECT MAX(importe) FROM ventas_paso WHERE dia = %s", (dia,))[0]
        if caro > 300:
            logging.warning("Pedido de %s € el %s: revísalo", caro, dia)

    @task
    def publicar(dia: str):
        ventas_de_paso.publicar(PostgresHook(postgres_conn_id="brujula"), dia)

    (cargar_paso("{{ ds }}") >> revisar_columnas >> revisar_tabla
     >> avisar_pedido_caro("{{ ds }}") >> publicar("{{ ds }}"))


cargar_con_revision()
