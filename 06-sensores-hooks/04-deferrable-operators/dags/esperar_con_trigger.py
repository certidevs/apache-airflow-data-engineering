from airflow.sdk import dag
from espera_fichero import EsperarFicheroOperator


@dag(schedule=None, tags=["brujula", "deferrable"])
def esperar_con_trigger():
    EsperarFicheroOperator(
        task_id="esperar_listo",
        ruta="/opt/airflow/trabajo/entrada/listo.csv",
    )


esperar_con_trigger()
