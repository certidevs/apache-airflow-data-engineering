"""Solución de la práctica 1 (Módulo 2)."""

import os
from io import StringIO

from airflow.configuration import AirflowConfigParser

CFG_INICIAL = """
[core]
default_timezone = Europe/Madrid

[dag_processor]
refresh_interval = 300
"""


def preparar_config() -> AirflowConfigParser:
    os.environ["AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL"] = "15"
    parser = AirflowConfigParser()
    parser.read_file(StringIO(CFG_INICIAL))
    return parser


if __name__ == "__main__":
    os.environ.pop("AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL", None)
    cfg = preparar_config()
    assert cfg.getint("dag_processor", "refresh_interval") == 15
    assert "AIRFLOW__DAG_PROCESSOR__REFRESH_INTERVAL" in os.environ
    assert cfg.get("core", "default_timezone") == "Europe/Madrid"
    print("OK: precedencia entre variable de entorno y airflow.cfg correcta.")
