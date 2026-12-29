import pendulum
from airflow.sdk import dag, task
from comprobar_csv import ComprobarCsvOperator


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula", "csv"],
)
def parte_csv_web():
    comprobar = ComprobarCsvOperator(
        task_id="comprobar_web",
        ruta="/opt/airflow/datos/canales/web.csv",
    )

    @task
    def anunciar(filas: int):
        print(f"El fichero de Web está bien: {filas} filas.")

    anunciar(comprobar.output)


parte_csv_web()
