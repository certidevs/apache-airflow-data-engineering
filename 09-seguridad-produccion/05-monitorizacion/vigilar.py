"""Vigila la salud de Airflow desde fuera. Uso: python3 vigilar.py [intervalo] [comprobaciones]"""
import json
import sys
import time
import urllib.request

URL = "http://localhost:8080/api/v2/monitor/health"
INTERVALO = int(sys.argv[1]) if len(sys.argv) > 1 else 60
MAXIMO = int(sys.argv[2]) if len(sys.argv) > 2 else 0  # 0: vigilar sin parar

inicio = time.monotonic()
anterior = None
intento = 0
while MAXIMO == 0 or intento < MAXIMO:
    try:
        with urllib.request.urlopen(URL, timeout=5) as respuesta:
            salud = json.load(respuesta)
        estado = " ".join(f"{pieza}={datos['status']}" for pieza, datos in salud.items())
    except OSError as error:
        estado = f"api-server sin respuesta: {error}"
    if estado != anterior:
        print(f"t+{time.monotonic() - inicio:.0f}s {estado}", flush=True)
        anterior = estado
    intento += 1
    time.sleep(INTERVALO)
