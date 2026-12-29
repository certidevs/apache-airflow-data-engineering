from datetime import datetime

from airflow.sdk import dag, task


@dag(schedule=None, start_date=datetime.now(), tags=["brujula"])
def con_now():
    @task
    def hola():
        print("hola")

    hola()


con_now()
