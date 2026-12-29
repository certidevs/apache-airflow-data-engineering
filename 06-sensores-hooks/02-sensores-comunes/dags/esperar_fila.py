from airflow.providers.common.sql.sensors.sql import SqlSensor
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "sensores"])
def esperar_fila():
    esperar = SqlSensor(
        task_id="esperar_pedidos_del_dia",
        conn_id="brujula",
        sql="SELECT COUNT(*) FROM ventas WHERE dia = DATE '2025-03-10'",
        poke_interval=30,
        timeout=300,
        mode="reschedule",
    )

    @task
    def decir_listo():
        print("Ya hay pedidos del día")

    esperar >> decir_listo()


esperar_fila()
