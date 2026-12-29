FROM apache/airflow:3.4.1

# dbt va en su propio entorno: sus dependencias chocan con las de Airflow
RUN python -m venv /opt/airflow/dbt-venv \
 && /opt/airflow/dbt-venv/bin/pip install --no-cache-dir \
    "dbt-core==1.12.8" "dbt-postgres==1.11.0"

# Cosmos va en el entorno de Airflow, con las restricciones oficiales de Airflow 3
RUN pip install --no-cache-dir \
    "apache-airflow==3.4.1" "astronomer-cosmos==1.16.1" \
    --constraint \
    https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.13.txt
