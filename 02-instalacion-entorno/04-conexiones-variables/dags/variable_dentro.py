"""Lee una variable dentro de la tarea: se consulta en cada ejecución."""
from airflow.sdk import Variable, dag, task


@dag(schedule=None, tags=["brujula"])
def variable_dentro():
    @task
    def mostrar():
        canal = Variable.get("canal_preferido", default="Web")
        print(f"Canal preferido: {canal}")

    mostrar()


variable_dentro()
