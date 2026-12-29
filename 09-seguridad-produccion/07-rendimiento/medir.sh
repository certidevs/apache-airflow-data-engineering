#!/bin/bash
# Cuánto ha durado cada ejecución de un DAG. Uso: bash medir.sh <dag>
docker compose exec -T scheduler airflow dags list-runs "$1" -o json | python3 -c '
import json, sys
from datetime import datetime

for e in sorted(json.load(sys.stdin), key=lambda e: e["run_after"]):
    if e["start_date"] and e["end_date"]:
        duracion = datetime.fromisoformat(e["end_date"]) - datetime.fromisoformat(e["start_date"])
        print(e["state"], round(duracion.total_seconds()), "s")
    else:
        print(e["state"])
'
