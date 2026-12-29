FROM apache/airflow:3.4.1
USER root
# Spark necesita una máquina virtual de Java
RUN apt-get update \
    && apt-get install -y --no-install-recommends default-jre-headless \
    && rm -rf /var/lib/apt/lists/*
ENV JAVA_HOME=/usr/lib/jvm/default-java
USER airflow
# El proveedor de Spark y pyspark, con la misma versión que el clúster
RUN pip install --no-cache-dir \
    "apache-airflow==3.4.1" \
    "apache-airflow-providers-apache-spark==6.4.0" \
    "pyspark[connect]==4.3.0" \
    --constraint \
    https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.13.txt
