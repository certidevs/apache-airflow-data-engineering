import pendulum
from airflow.timetables.base import TimeRestriction
from airflow.timetables.interval import CronDataIntervalTimetable
from airflow.timetables.trigger import CronTriggerTimetable

inicio = pendulum.datetime(2025, 3, 10, 0, 0, tz="Europe/Madrid")
rest = TimeRestriction(earliest=inicio, latest=None, catchup=True)

for nombre, tt in [
    ("Cron en texto", CronTriggerTimetable("0 6 * * *", timezone="Europe/Madrid")),
    ("Con intervalo", CronDataIntervalTimetable("0 6 * * *", timezone="Europe/Madrid")),
]:
    info = tt.next_dagrun_info(last_automated_data_interval=None, restriction=rest)
    print(nombre, "-> run_after:", info.run_after, "start:", info.data_interval.start)
