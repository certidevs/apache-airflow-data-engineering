#!/bin/bash
# Marca como fallida una tarea en marcha, con la API de Airflow.
# Uso: bash scripts/parar_tarea.sh <dag> <run_id> <tarea>
api="http://$(docker compose port api-server 8080)"
token=$(curl -s -X POST "$api/auth/token" -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "brujula"}' \
  | sed 's/.*"access_token":"\([^"]*\)".*/\1/')
curl -s -o /dev/null -w "HTTP %{http_code}\n" -X PATCH \
  "$api/api/v2/dags/$1/dagRuns/$2/taskInstances/$3" \
  -H "Authorization: Bearer $token" -H "Content-Type: application/json" \
  -d '{"new_state": "failed"}'
