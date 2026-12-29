"""Lee una variable fuera de la tarea: se consulta cada vez que se lee el fichero."""
from airflow.sdk import Variable, dag, task

CANAL = Variable.get("canal_preferido", default="Web")
print(f"LECTURA del fichero: canal={CANAL}")


@dag(schedule=None, tags=["brujula"])
def variable_fuera():
    @task
    def mostrar():
        print(f"Canal preferido: {CANAL}")

    mostrar()


variable_fuera()
