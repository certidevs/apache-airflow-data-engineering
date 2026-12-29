"""Solución de la práctica 3 (Módulo 3)."""

import pendulum
from airflow.timetables.base import TimeRestriction
from airflow.timetables.interval import CronDataIntervalTimetable


def crear_timetable():
    return CronDataIntervalTimetable("0 7 * * *", timezone="Europe/Madrid")


if __name__ == "__main__":
    tt = crear_timetable()
    inicio = pendulum.datetime(2025, 3, 10, 0, 0, tz="Europe/Madrid")
    rest = TimeRestriction(earliest=inicio, latest=None, catchup=True)
    info = tt.next_dagrun_info(last_automated_data_interval=None, restriction=rest)
    inicio_local = info.data_interval.start.in_timezone("Europe/Madrid")
    ejecucion_local = info.run_after.in_timezone("Europe/Madrid")
    assert inicio_local.day == 10 and ejecucion_local.day == 11
    print("OK: timetable configurado para procesar el intervalo anterior.")
