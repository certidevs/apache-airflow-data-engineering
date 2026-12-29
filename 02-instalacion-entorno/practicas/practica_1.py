"""Práctica 1 (Módulo 2): precedencia de variables de entorno en la configuración.

Enunciado:
Airflow lee la configuración por capas: una variable de entorno con el formato
`AIRFLOW__<SECCION>__<CLAVE>` manda sobre `airflow.cfg`. Configura el objeto
`AirflowConfigParser` y el entorno de proceso para que:
  - `dag_processor.refresh_interval` valga `15` (vía variable de entorno).
  - `core.default_timezone` valga `"Europe/Madrid"` (vía fichero cfg).

Ejecuta:
    uv run python 02-instalacion-entorno/practicas/practica_1.py
"""

import os
from io import StringIO

from airflow.configuration import AirflowConfigParser

CFG_INICIAL = """
[core]
default_timezone = UTC

[dag_processor]
refresh_interval = 300
"""


def preparar_config() -> AirflowConfigParser:
    # TODO: define la variable de entorno que sobrescribe dag_processor.refresh_interval a "15"
    # TODO: cambia default_timezone a "Europe/Madrid" en el cfg cargado
    parser = AirflowConfigParser()
    parser.read_file(StringIO(CFG_INICIAL))
    return parser


if __name__ == "__main__":
    os.environ.pop("AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL", None)
    cfg = preparar_config()
    assert cfg.getint("dag_processor", "refresh_interval") == 15, (
        "dag_processor.refresh_interval debe valer 15 mediante la variable "
        "AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL."
    )
    assert "AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL" in os.environ, (
        "Debes fijar la variable AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL en os.environ."
    )
    assert cfg.get("core", "default_timezone") == "Europe/Madrid", (
        "core.default_timezone debe ser 'Europe/Madrid'."
    )
    print("OK: precedencia entre variable de entorno y airflow.cfg correcta.")
