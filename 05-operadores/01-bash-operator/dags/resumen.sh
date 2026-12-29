#!/usr/bin/env bash
set -euo pipefail
grep "^[^,]*,[^,]*,${DIA} " /opt/airflow/datos/pedidos.csv | wc -l | tr -d ' '
