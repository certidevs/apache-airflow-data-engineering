from airflow.providers.standard.sensors.filesystem import FileSensor
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "sensores"])
def espera_informe():
    for nombre, opcional in [("ventas", False), ("opiniones", True)]:
        esperar = FileSensor(
            task_id=f"esperar_{nombre}",
            filepath=f"/opt/airflow/trabajo/entrada/{nombre}.csv",
            fs_conn_id="fs_default",
            poke_interval=5,
            timeout=15,
            mode="reschedule",
            soft_fail=opcional,
        )

        @task(task_id=f"cargar_{nombre}")
        def cargar():
            print("Cargado")

        esperar >> cargar()


espera_informe()
