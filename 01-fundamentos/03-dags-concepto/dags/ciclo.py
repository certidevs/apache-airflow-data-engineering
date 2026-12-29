# Ejemplo intencional de error: provoca un ciclo entre revisar y cargar para ver
# cómo lo informa airflow dags list-import-errors.
from airflow.sdk import dag, task


@dag(schedule=None)
def ciclo():
    @task
    def revisar():
        pass

    @task
    def cargar():
        pass

    revision = revisar()
    carga = cargar()
    revision >> carga
    carga >> revision


ciclo()
