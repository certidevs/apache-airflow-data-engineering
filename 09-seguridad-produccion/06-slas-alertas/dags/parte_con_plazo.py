import time
from datetime import timedelta

from airflow.sdk import DeadlineAlert, DeadlineReference, SyncCallback, dag, task

from avisos import aviso_plazo


@dag(
    schedule=None,
    tags=["brujula"],
    deadline=DeadlineAlert(
        reference=DeadlineReference.DAGRUN_QUEUED_AT,
        interval=timedelta(minutes=1),
        callback=SyncCallback(aviso_plazo),
    ),
)
def parte_con_plazo():
    @task
    def esperar_parte():
        time.sleep(90)

    esperar_parte()


parte_con_plazo()
