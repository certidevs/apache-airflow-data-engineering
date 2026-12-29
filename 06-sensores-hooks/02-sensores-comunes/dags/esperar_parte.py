from datetime import timedelta

from airflow.providers.standard.sensors.external_task import ExternalTaskSensor
from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "sensores"])
def esperar_parte():
    esperar = ExternalTaskSensor(
        task_id="esperar_parte_diario",
        external_dag_id="parte_diario",
        external_task_id="escribir_parte",
        execution_delta=timedelta(hours=1),
        failed_states=["failed", "upstream_failed", "skipped"],
        poke_interval=30,
        timeout=300,
        mode="reschedule",
    )

    @task
    def decir_listo():
        print("El parte está escrito")

    esperar >> decir_listo()


esperar_parte()
