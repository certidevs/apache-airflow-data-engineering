# Ejemplo intencional de fallo: falta la llamada final sin_llamada(), por lo que
# Airflow no detecta el DAG ni informa de ningún error de importación.
from airflow.sdk import dag, task


@dag(schedule=None)
def sin_llamada():
    @task
    def saludar():
        print("Hola")

    saludar()
