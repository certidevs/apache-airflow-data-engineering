"""Práctica 1 (Módulo 6): configura un sensor que no bloquee el worker.

Enunciado:
En Brújula un fichero llega entre las 06:00 y las 06:30, y si no llega no debe
romper el resto del parte diario. Ajusta `crear_sensor()` para usar:
  - `mode="reschedule"` (libera el worker entre comprobaciones)
  - `poke_interval=60`
  - `timeout=1800`
  - `soft_fail=True`

Ejecuta:
    uv run python 06-sensores-hooks/practicas/practica_1.py
"""

from airflow.providers.standard.sensors.filesystem import FileSensor


def crear_sensor() -> FileSensor:
    # TODO: cambia mode, poke_interval, timeout y soft_fail
    return FileSensor(
        task_id="esperar_exportacion",
        filepath="/opt/airflow/datos/exportacion.csv",
        mode="poke",
        poke_interval=10,
        timeout=60,
        soft_fail=False,
    )


if __name__ == "__main__":
    sensor = crear_sensor()
    assert sensor.mode == "reschedule", "Usa mode='reschedule' para liberar el worker."
    assert sensor.poke_interval == 60, "Fija poke_interval=60."
    assert sensor.timeout == 1800, "Fija timeout=1800."
    assert sensor.soft_fail is True, "Activa soft_fail=True."
    print("OK: FileSensor configurado para esperas largas sin bloquear el worker.")
