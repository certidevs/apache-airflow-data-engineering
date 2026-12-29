from airflow.sdk import Param, dag, get_current_context, task


@dag(schedule=None, tags=["brujula"], params={"canal": Param("web", enum=["app", "tienda", "web"], type="string")})
def carga_dia():
    @task
    def contar():
        print(f"Canal a cargar: {get_current_context()['params']['canal']}")

    contar()


carga_dia()
