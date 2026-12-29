import csv

from airflow.sdk import BaseOperator

CABECERA = ["pedido_id", "cliente_id", "fecha", "canal", "estado"]


class SinPlantillaOperator(BaseOperator):
    template_fields = ()

    def __init__(self, ruta, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta

    def execute(self, context):
        with open(self.ruta, encoding="utf-8", newline="") as fichero:
            return sum(1 for _ in csv.DictReader(fichero))


class EnInitOperator(BaseOperator):
    template_fields = ("ruta",)

    def __init__(self, ruta, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta
        with open(ruta, encoding="utf-8", newline="") as fichero:
            self.filas = sum(1 for _ in csv.DictReader(fichero))
        self.log.info("EnInitOperator.__init__: leí %s filas de %s", self.filas, ruta)

    def execute(self, context):
        return self.filas
