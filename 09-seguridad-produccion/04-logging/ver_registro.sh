#!/bin/bash
# Pide a la API el registro de una tarea, como hace la interfaz.
# Uso: bash ver_registro.sh <dag> <run_id> <tarea>
BASE=http://localhost:8080
TOKEN=$(curl -s -X POST "$BASE/auth/token" -H 'Content-Type: application/json' \
  -d '{"username":"admin","password":"brujula"}' \
  | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])')
curl -s -H "Authorization: Bearer $TOKEN" -H 'Accept: application/json' \
  "$BASE/api/v2/dags/$1/dagRuns/$2/taskInstances/$3/logs/1" \
  | python3 -c 'import sys,json
for linea in json.load(sys.stdin)["content"]:
    if not linea["event"].startswith("::"):
        print(linea.get("level", ""), linea["event"])'
