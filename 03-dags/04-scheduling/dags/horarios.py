from datetime import UTC
from pathlib import Path
from zoneinfo import ZoneInfo

import pendulum
from airflow.sdk import CronDataIntervalTimetable, dag, task

MADRID = ZoneInfo("Europe/Madrid")


def madrid(fecha) -> str:
    return fecha.astimezone(MADRID).strftime("%d/%m %H:%M")


def crear(dag_id: str, horario):
    @dag(
        dag_id=dag_id,
        schedule=horario,
        start_date=pendulum.datetime(2025, 3, 28, tz="Europe/Madrid"),
        end_date=pendulum.datetime(2025, 3, 31, 6, tz="Europe/Madrid"),
        catchup=True,
        max_active_runs=1,
        tags=["brujula", "horario"],
    )
    def definicion():
        @task
        def anotar(ds: str, data_interval_start, data_interval_end, dag_run):
            sale = dag_run.run_after
            linea = (
                f"sale {madrid(sale)} ({sale.astimezone(UTC):%H:%M} UTC)  ds {ds}  "
                f"de {madrid(data_interval_start)} a {madrid(data_interval_end)}"
            )
            with Path(f"/opt/airflow/trabajo/{dag_id}.txt").open("a") as fichero:
                fichero.write(linea + "\n")

        anotar()

    definicion()


crear("hora_texto", "0 6 * * *")
crear("hora_intervalo", CronDataIntervalTimetable("0 6 * * *", timezone="Europe/Madrid"))
