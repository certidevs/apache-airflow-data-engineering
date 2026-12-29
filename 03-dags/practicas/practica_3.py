"""Práctica 3 (Módulo 3): elige el timetable que procesa el día anterior.

Enunciado:
Un informe diario se lanza a las 07:00 hora de Madrid y debe cargar los datos
del día anterior (intervalo desde el día 10 a las 07:00 hasta el día 11 a las
07:00, ejecutándose el día 11). Devuelve el *timetable* correcto en
`crear_timetable()`.

Ejecuta:
    uv run python 03-dags/practicas/practica_3.py
"""

import pendulum
from airflow.timetables.base import TimeRestriction
from airflow.timetables.trigger import CronTriggerTimetable


def crear_timetable():
    # TODO: sustituye CronTriggerTimetable por el timetable de intervalos de datos
    return CronTriggerTimetable("0 7 * * *", timezone="Europe/Madrid")


if __name__ == "__main__":
    tt = crear_timetable()
    inicio = pendulum.datetime(2025, 3, 10, 0, 0, tz="Europe/Madrid")
    rest = TimeRestriction(earliest=inicio, latest=None, catchup=True)
    info = tt.next_dagrun_info(last_automated_data_interval=None, restriction=rest)
    inicio_local = info.data_interval.start.in_timezone("Europe/Madrid")
    ejecucion_local = info.run_after.in_timezone("Europe/Madrid")
    assert inicio_local.day == 10 and ejecucion_local.day == 11, (
        f"Se esperaba procesar el día 10 ejecutándose el día 11, "
        f"pero salió start={inicio_local} y run_after={ejecucion_local}."
    )
    print("OK: timetable configurado para procesar el intervalo anterior.")
