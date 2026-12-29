from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag


@dag(schedule=None, tags=["brujula", "sensores"])
def ocho_en_reschedule():
    for numero in range(1, 9):
        FileSensor(
            task_id=f"esperar_{numero}",
            filepath=f"/opt/airflow/trabajo/entrada/falta-{numero}.csv",
            fs_conn_id="fs_default",
            poke_interval=30,
            timeout=90,
            mode="reschedule",
        )


ocho_en_reschedule()
