#!/bin/bash
# Resume el clúster: el worker, las aplicaciones activas y las terminadas.
docker compose exec -T scheduler python -c '
import json, urllib.request
d = json.load(urllib.request.urlopen("http://spark-master:8080/json/"))
for w in d["workers"]:
    print("worker", w["state"], w["coresused"], "de", w["cores"], "núcleos en uso")
for a in d["activeapps"]:
    print("activa", a["name"].split(".")[-1], a["state"])
for a in d["completedapps"]:
    print("terminada", a["name"], a["state"])
'
