#!/bin/bash
# Qué DAG ve cada persona y qué puede hacer con ellos.
BASE=http://localhost:8080
for USUARIO in ana vera; do
  TOKEN=$(curl -s -X POST "$BASE/auth/token" -H 'Content-Type: application/json' \
    -d "{\"username\":\"$USUARIO\",\"password\":\"brujula-$USUARIO\"}" \
    | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])')
  AUTH="Authorization: Bearer $TOKEN"
  echo "$USUARIO ve: $(curl -s -H "$AUTH" "$BASE/api/v2/dags" | python3 -c 'import sys,json; print(", ".join(d["dag_id"] for d in json.load(sys.stdin)["dags"]))')"
  echo "$USUARIO abre parte_diario:  $(curl -s -o /dev/null -w '%{http_code}' -H "$AUTH" "$BASE/api/v2/dags/parte_diario")"
  echo "$USUARIO lanza parte_ventas: $(curl -s -o /dev/null -w '%{http_code}' -X POST -H "$AUTH" -H 'Content-Type: application/json' -d '{"logical_date":null}' "$BASE/api/v2/dags/parte_ventas/dagRuns")"
done
