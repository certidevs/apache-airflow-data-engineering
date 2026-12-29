from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula", "medir"])
def una_tarea():
    @task
    def revisar(nombre: str):
        print(nombre)

    revisar.expand(nombre=["pedidos.csv", "lineas_pedido.csv", "productos.csv"])


una_tarea()
