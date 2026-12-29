import asyncio
from pathlib import Path

from airflow.sdk import BaseOperator
from airflow.triggers.base import BaseTrigger, TriggerEvent


class FicheroTrigger(BaseTrigger):
    def __init__(self, ruta: str, intervalo: int = 5):
        super().__init__()
        self.ruta = ruta
        self.intervalo = intervalo

    def serialize(self):
        argumentos = {"ruta": self.ruta, "intervalo": self.intervalo}
        return ("espera_fichero.FicheroTrigger", argumentos)

    async def run(self):
        while not Path(self.ruta).exists():
            await asyncio.sleep(self.intervalo)
        yield TriggerEvent({"ruta": self.ruta})


class EsperarFicheroOperator(BaseOperator):
    def __init__(self, ruta: str, intervalo: int = 5, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta
        self.intervalo = intervalo

    def execute(self, context):
        self.defer(
            trigger=FicheroTrigger(self.ruta, self.intervalo),
            method_name="execute_complete",
        )

    def execute_complete(self, context, event):
        print(f"Ha llegado {event['ruta']}")
