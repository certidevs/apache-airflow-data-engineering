from datetime import timedelta

from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "reintentos"])
def reintentos():
    @task(
        retries=2,
        retry_delay=timedelta(seconds=5),
        retry_exponential_backoff=2.0,
    )
    def descargar(ti):
        if ti.try_number < 3:
            raise ConnectionError("la red se ha cortado")
        print(f"descargado en el intento {ti.try_number}")

    descargar()


reintentos()
