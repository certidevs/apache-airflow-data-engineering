"""Solución de la práctica 1 (Módulo 3)."""

import pendulum
from airflow.dag_processing.dagbag import DagBag
from airflow.sdk import dag, task


@dag(
    dag_id="envios_diarios",
    schedule="0 7 * * *",
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    max_active_runs=1,
    tags=["logistica"],
    default_args={"retries": 2},
)
def envios_diarios():
    @task
    def contar_envios():
        return 12

    contar_envios()


envios_diarios()


if __name__ == "__main__":
    bag = DagBag(dag_folder=__file__)
    assert not bag.import_errors
    d = bag.dags["envios_diarios"]
    assert d.start_date.tzinfo is not None
    local = d.start_date.in_timezone("Europe/Madrid")
    assert (local.year, local.month, local.day) == (2025, 3, 1)
    assert d.catchup is False
    assert d.max_active_runs == 1
    assert "logistica" in d.tags
    assert d.get_task("contar_envios").retries == 2
    print("OK: DAG envios_diarios configurado correctamente.")
