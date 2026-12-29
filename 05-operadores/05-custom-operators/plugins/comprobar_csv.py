import csv

from airflow.sdk import BaseOperator

CABECERA = ["pedido_id", "cliente_id", "fecha", "canal", "estado"]


class ComprobarCsvOperator(BaseOperator):
    template_fields = ("ruta",)

    def __init__(self, ruta, **kwargs):
        super().__init__(**kwargs)
        self.ruta = ruta

    def execute(self, context):
        with open(self.ruta, encoding="utf-8", newline="") as fichero:
            lector = csv.DictReader(fichero)
            if lector.fieldnames != CABECERA:
                raise ValueError(f"La cabecera de {self.ruta} no es {CABECERA}: {lector.fieldnames}")
            filas = sum(1 for _ in lector)
        if filas == 0:
            raise ValueError(f"{self.ruta} no tiene ninguna fila")
        self.log.info("%s: cabecera correcta y %s filas", self.ruta, filas)
        return filas
