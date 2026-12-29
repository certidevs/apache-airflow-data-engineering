import pendulum
from airflow.sdk import dag, get_current_context, task
from airflow.timetables.interval import CronDataIntervalTimetable


@dag(
    dag_id="ventas_heredado",
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    schedule=CronDataIntervalTimetable("0 6 * * *", timezone="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def ventas_heredado():
    @task
    def contar_ejecuciones():
        contexto = get_current_context()
        print("Fecha lógica:", contexto["logical_date"])

    contar_ejecuciones()


ventas_heredado()
