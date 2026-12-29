"""API de Brújula para pruebas: catálogo por páginas y dos llamadas a la vez."""
import csv
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

CLAVE = "Bearer clave-de-prueba"
PRODUCTOS = list(csv.DictReader(open("/datos/productos.csv", encoding="utf-8")))
TAMANO = 10
PAGINAS = -(-len(PRODUCTOS) // TAMANO)
PLAZAS = threading.BoundedSemaphore(2)


class Api(BaseHTTPRequestHandler):
    def responder(self, codigo, cuerpo):
        datos = json.dumps(cuerpo, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        ruta = urlparse(self.path)
        params = parse_qs(ruta.query)
        if self.headers.get("Authorization") != CLAVE:
            return self.responder(401, {"error": "falta la clave"})
        if ruta.path == "/v1/caida":
            return self.responder(500, {"error": "fallo interno"})
        if ruta.path != "/v1/productos":
            return self.responder(404, {"error": "no existe"})
        if not PLAZAS.acquire(blocking=False):
            return self.responder(429, {"error": "demasiadas llamadas a la vez"})
        try:
            time.sleep(int(params.get("segundos", ["0"])[0]))
            pagina = int(params.get("pagina", ["1"])[0])
            inicio = (pagina - 1) * TAMANO
            return self.responder(200, {
                "pagina": pagina,
                "paginas": PAGINAS,
                "productos": PRODUCTOS[inicio:inicio + TAMANO],
            })
        finally:
            PLAZAS.release()


ThreadingHTTPServer(("0.0.0.0", 8000), Api).serve_forever()
