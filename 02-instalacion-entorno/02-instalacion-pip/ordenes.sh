#!/usr/bin/env bash
# Instalación de Apache Airflow con pip: las órdenes de la lección, en orden.
# Cópialas de una en una en una terminal abierta en una carpeta tuya, fuera de este repositorio.

# === Preparar el proyecto ===

mkdir airflow-prueba && cd airflow-prueba
uv init --bare --python 3.13
uv python pin 3.13
export AIRFLOW_HOME=$PWD/home

# === Instalar con el fichero de constraints ===

URL=https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.13.txt
uv add "apache-airflow[postgres]" --constraint $URL --quiet
uv run airflow version

# === Qué cambia sin las constraints ===

uv add apache-airflow-providers-http
uv remove apache-airflow-providers-http --quiet
uv add apache-airflow-providers-http --constraint $URL

# === Arrancar todo con una orden ===

uv run airflow standalone > standalone.log 2>&1 &
PID=$!
until grep -q "Airflow is ready" standalone.log; do sleep 5; done
grep -E "Airflow is ready|Password for user" standalone.log
cat $AIRFLOW_HOME/simple_auth_manager_passwords.json.generated; echo

# === Pararlo sin dejar procesos vivos ===

kill $PID
sleep 10
ps -ax -o pgid=,command= | grep "^ *$PID " | grep -o "airflow [a-z_-]*" | sort

kill -INT -- -$PID
sleep 20
ps -ax -o pgid= | grep -c "^ *$PID$"

# === Tu turno ===

rm $AIRFLOW_HOME/simple_auth_manager_passwords.json.generated
uv run airflow standalone > standalone.log 2>&1 &
PID=$!
until grep -q "Airflow is ready" standalone.log; do sleep 5; done
cat $AIRFLOW_HOME/simple_auth_manager_passwords.json.generated; echo
sleep 30
kill -INT -- -$PID
sleep 20
ps -ax -o pgid= | grep -c "^ *$PID$"
