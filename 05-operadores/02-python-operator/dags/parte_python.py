import pendulum
from airflow.sdk import dag, task


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"), tags=["brujula", "python"])
def parte_python():
    @task
    def version_del_entorno() -> str:
        import pandas as pd
        return pd.__version__

    @task.virtualenv(requirements=["pandas==2.2.3"])
    def version_aislada(dia: str) -> str:
        import pandas as pd
        return f"{pd.__version__} para {dia}"

    @task.external_python(python="/opt/airflow/trabajo/pandas2/bin/python")
    def version_externa() -> str:
        import pandas as pd
        return pd.__version__

    @task
    def resumir(una: str, otra: str, externa: str):
        print(f"Entorno de Airflow: pandas {una}. Aislado: pandas {otra}. Externo: pandas {externa}.")

    resumir(version_del_entorno(), version_aislada("{{ ds }}"), version_externa())


parte_python()
