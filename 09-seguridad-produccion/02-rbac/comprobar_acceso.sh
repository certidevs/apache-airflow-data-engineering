#!/bin/bash
# Lee las contraseñas generadas y prueba tres permisos con cada usuario.
BASE=http://localhost:8080
CLAVES=$(docker compose exec -T api-server cat /opt/airflow/claves.json)
pedir_token() {
  curl -s -X POST "$BASE/auth/token" -H 'Content-Type: application/json' \
    -d "{\"username\":\"$1\",\"password\":\"$(echo "$CLAVES" | python3 -c "import sys,json; print(json.load(sys.stdin)['$1'])")\"}" \
    | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])'
}
for USUARIO in ana luis; do
  AUTH="Authorization: Bearer $(pedir_token "$USUARIO")"
  echo "$USUARIO lista los DAG:        $(curl -s -o /dev/null -w '%{http_code}' -H "$AUTH" "$BASE/api/v2/dags")"
  echo "$USUARIO lista conexiones:     $(curl -s -o /dev/null -w '%{http_code}' -H "$AUTH" "$BASE/api/v2/connections")"
  echo "$USUARIO lanza parte_diario:   $(curl -s -o /dev/null -w '%{http_code}' -X POST -H "$AUTH" -H 'Content-Type: application/json' -d '{"logical_date":null}' "$BASE/api/v2/dags/parte_diario/dagRuns")"
done
