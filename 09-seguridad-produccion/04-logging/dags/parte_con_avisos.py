import logging

from airflow.sdk import dag, task

logger = logging.getLogger(__name__)


@dag(schedule=None, tags=["brujula"])
def parte_con_avisos():
    @task
    def revisar_canales():
        print("Reviso los canales")
        logger.info("Canales recibidos: web, app y tienda")
        logger.warning("El fichero de tienda llega con retraso")

    revisar_canales()


parte_con_avisos()
