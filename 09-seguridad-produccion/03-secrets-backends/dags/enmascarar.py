from airflow.sdk import BaseHook, dag, task
from airflow.sdk.log import mask_secret


@dag(schedule=None, tags=["brujula"])
def enmascarar():
    @task
    def imprimir():
        conexion = BaseHook.get_connection("brujula")
        print(f"La contraseña de la conexión es {conexion.password}")
        mask_secret("clave-de-los-pagos")
        print("La clave del proveedor es clave-de-los-pagos")
        mask_secret("abc")
        print("Una clave demasiado corta: abc")

    imprimir()


enmascarar()
