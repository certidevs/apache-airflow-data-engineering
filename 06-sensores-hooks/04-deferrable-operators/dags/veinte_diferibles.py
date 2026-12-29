from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag


@dag(schedule=None, tags=["brujula", "deferrable"])
def veinte_diferibles():
    for numero in range(1, 21):
        FileSensor(
            task_id=f"esperar_{numero}",
            filepath=f"/opt/airflow/trabajo/entrada/falta-{numero}.csv",
            fs_conn_id="fs_default",
            poke_interval=10,
            timeout=900,
            deferrable=True,
        )


veinte_diferibles()
