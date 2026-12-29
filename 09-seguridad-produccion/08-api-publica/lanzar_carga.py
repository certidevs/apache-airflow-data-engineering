"""Lanza carga_dia por la API y espera a que termine. Uso: python3 lanzar_carga.py <usuario> <contraseña> [canal]"""
import json
import sys
import time
import urllib.error
import urllib.request

BASE = "http://localhost:8080"
USUARIO, CLAVE = sys.argv[1], sys.argv[2]
CANAL = sys.argv[3] if len(sys.argv) > 3 else "web"


def pedir(url, datos=None, token=None):
    cabeceras = {"Content-Type": "application/json"}
    if token:
        cabeceras["Authorization"] = f"Bearer {token}"
    peticion = urllib.request.Request(
        url, data=json.dumps(datos).encode() if datos is not None else None,
        headers=cabeceras, method="POST" if datos is not None else "GET")
    try:
        with urllib.request.urlopen(peticion) as respuesta:
            return respuesta.status, json.load(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)


estado, cuerpo = pedir(f"{BASE}/auth/token", {"username": USUARIO, "password": CLAVE})
if estado != 201:
    sys.exit(f"Sin token: {estado} {cuerpo['detail']}")
token = cuerpo["access_token"]

estado, cuerpo = pedir(f"{BASE}/api/v2/dags/carga_dia/dagRuns",
                       {"logical_date": None, "conf": {"canal": CANAL}}, token)
if estado != 200:
    sys.exit(f"No se ha creado: {estado} {cuerpo['detail']}")
run_id = cuerpo["dag_run_id"]
print("Creada:", estado, run_id)

while True:
    _, cuerpo = pedir(f"{BASE}/api/v2/dags/carga_dia/dagRuns/{run_id}", token=token)
    if cuerpo["state"] in ("success", "failed"):
        print("Terminó en:", cuerpo["state"])
        break
    time.sleep(2)
