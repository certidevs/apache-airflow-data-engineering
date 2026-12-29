"""Suma el importe entregado por mes de un año. Lo ejecuta el clúster Spark."""
import argparse
import time

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def calcular(spark, anio, salida):
    pedidos = spark.read.csv("/opt/airflow/datos/pedidos.csv", header=True)
    lineas = spark.read.csv("/opt/airflow/datos/lineas_pedido.csv", header=True)

    fecha = F.to_timestamp("fecha", "yyyy-MM-dd HH:mm")
    entregados = (
        pedidos.filter((F.col("estado") == "Entregado") & (F.year(fecha) == anio))
        .select("pedido_id", F.date_format(fecha, "yyyy-MM").alias("mes"))
    )
    importe = (
        F.col("unidades").cast("int")
        * F.col("precio").cast("decimal(10,2)")
        * (1 - F.col("descuento").cast("decimal(4,2)"))
    )
    resumen = (
        lineas.join(entregados, "pedido_id")
        .groupBy("mes")
        .agg(F.round(F.sum(importe), 2).alias("importe"))
        .orderBy("mes")
    )
    resumen.coalesce(1).write.mode("overwrite").option("header", True).csv(salida)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--anio", required=True, type=int)
    parser.add_argument("--salida", required=True)
    parser.add_argument("--pausa", type=int, default=0)
    args = parser.parse_args()

    spark = SparkSession.builder.appName(f"ventas_{args.anio}").getOrCreate()
    calcular(spark, args.anio, args.salida)
    time.sleep(args.pausa)  # Solo para la prueba de parar
    spark.stop()


if __name__ == "__main__":
    main()
