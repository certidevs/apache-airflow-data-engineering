FROM apache/airflow:3.4.1
ARG RESTRICCIONES=https://raw.githubusercontent.com/apache/airflow
RUN pip install --no-cache-dir \
    "apache-airflow==3.4.1" \
    "apache-airflow-providers-apache-kafka==3.1.0" \
    "apache-airflow-providers-common-messaging==2.2.0" \
    --constraint "${RESTRICCIONES}/constraints-3.4.1/constraints-3.13.txt"
