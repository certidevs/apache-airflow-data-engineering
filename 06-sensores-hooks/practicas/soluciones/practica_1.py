"""Solución de la práctica 1 (Módulo 6)."""

from airflow.providers.standard.sensors.filesystem import FileSensor


def crear_sensor() -> FileSensor:
    return FileSensor(
        task_id="esperar_exportacion",
        filepath="/opt/airflow/datos/exportacion.csv",
        mode="reschedule",
        poke_interval=60,
        timeout=1800,
        soft_fail=True,
    )


if __name__ == "__main__":
    sensor = crear_sensor()
    assert sensor.mode == "reschedule"
    assert sensor.poke_interval == 60
    assert sensor.timeout == 1800
    assert sensor.soft_fail is True
    print("OK: FileSensor configurado para esperas largas sin bloquear el worker.")
