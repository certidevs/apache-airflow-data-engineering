"""xcom_pull a mano: con task_ids y sin él, para ver el fallo."""
import pendulum
from airflow.sdk import dag, task


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def xcom_pull():
    @task
    def leer() -> dict:
        return {"pedidos": 9, "canal": "Web"}

    @task
    def usar_con_id(**context):
        datos = context["ti"].xcom_pull(task_ids="leer")
        print(f"Con task_ids: {datos}")

    @task
    def usar_sin_id(**context):
        datos = context["ti"].xcom_pull()
        print(f"Sin task_ids: {datos}")
        print(f"Pedidos: {datos['pedidos']}")

    leer_task = leer()
    leer_task >> usar_con_id()
    leer_task >> usar_sin_id()


xcom_pull()
