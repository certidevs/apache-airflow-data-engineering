from datetime import timedelta

from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag


@dag(schedule=None, tags=["brujula", "deferrable"], dagrun_timeout=timedelta(seconds=90))
def veinte_en_poke():
    for numero in range(1, 21):
        FileSensor(
            task_id=f"esperar_{numero}",
            filepath=f"/opt/airflow/trabajo/entrada/falta-{numero}.csv",
            fs_conn_id="fs_default",
            poke_interval=30,
            timeout=600,
            mode="poke",
        )


veinte_en_poke()
