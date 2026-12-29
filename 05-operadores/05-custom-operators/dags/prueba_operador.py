import pendulum
from airflow.sdk import dag
from comprobar_csv_roto import EnInitOperator, SinPlantillaOperator

@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"), tags=["prueba"])
def prueba_operador():
    SinPlantillaOperator(
        task_id="sin_plantilla",
        ruta="/opt/airflow/datos/canales/{{ ds }}.csv",
    )
    EnInitOperator(task_id="en_init", ruta="/opt/airflow/datos/canales/app.csv")

prueba_operador()
