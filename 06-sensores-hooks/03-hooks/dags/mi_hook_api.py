import json
import urllib.request

from airflow.sdk import BaseHook, dag, task


class ApiBrujulaHook(BaseHook):
    def __init__(self, conn_id: str = "api_brujula"):
        super().__init__()
        self.conn_id = conn_id

    def get_conn(self) -> str:
        conexion = self.get_connection(self.conn_id)
        return f"{conexion.schema}://{conexion.host}:{conexion.port}"

    def version(self) -> str:
        url = f"{self.get_conn()}/api/v2/version"
        with urllib.request.urlopen(url, timeout=10) as respuesta:
            return json.load(respuesta)["version"]


@dag(schedule=None, tags=["brujula", "hooks"])
def mi_hook_api():
    @task
    def leer_version():
        print(f"Versión del servidor: {ApiBrujulaHook().version()}")

    leer_version()


mi_hook_api()
