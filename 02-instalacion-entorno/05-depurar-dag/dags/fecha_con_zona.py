"""Un DAG que también se puede ejecutar con python."""
import pendulum

from airflow.sdk import dag, task


@dag(schedule=None, start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"))
def fecha_con_zona():
    @task
    def saludar():
        canal = "Web"
        print(f"hola desde la tarea, canal {canal}")

    saludar()


mi_dag = fecha_con_zona()

if __name__ == "__main__":
    mi_dag.test(logical_date=pendulum.datetime(2025, 3, 10, tz="Europe/Madrid"))
