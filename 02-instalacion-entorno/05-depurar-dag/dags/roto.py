"""Import roto: el módulo que falta impide que el DAG aparezca."""
from modulo_que_no_existe import contar

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def roto():
    @task
    def contar_pedidos():
        return contar()

    contar_pedidos()


roto()
