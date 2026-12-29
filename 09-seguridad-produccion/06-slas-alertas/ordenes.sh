#!/usr/bin/env bash
# SLAs, alertas y callbacks en Apache Airflow: las órdenes de la lección, en orden.
# Antes, desde la carpeta del repositorio: uv run python preparar.py 09-seguridad-produccion/06-slas-alertas
# Después, cópialas de una en una en una terminal abierta en datos/brujula-apache-airflow.

# === Para empezar ===

docker compose up -d --wait

# === Un plazo que salta con el DAG en marcha ===

sleep 30
docker compose exec scheduler airflow dags unpause parte_con_plazo
docker compose exec scheduler airflow dags trigger parte_con_plazo
sleep 75
cat trabajo/avisos.txt
docker compose exec scheduler airflow dags list-runs parte_con_plazo -o plain

# === El aviso que falla sin que te enteres ===

sleep 30
sed -i.bak 's#airflow/trabajo/#airflow/datos/#' plugins/avisos.py
docker compose restart scheduler
sleep 30
docker compose exec scheduler airflow dags trigger parte_con_plazo
sleep 110
docker compose exec scheduler airflow dags list-runs parte_con_plazo -o plain
docker compose logs scheduler | grep -o "Callback execution failed: .*Error.*avisos.txt'" | head -1
mv plugins/avisos.py.bak plugins/avisos.py
docker compose restart scheduler

# === Un aviso por ejecución o uno por tarea ===

sleep 30
docker compose exec scheduler airflow dags unpause parte_tres_canales
docker compose exec scheduler airflow dags trigger parte_tres_canales
sleep 45
cat trabajo/fallos.txt

# === El aviso por correo ===

docker compose up -d --wait
sleep 30
docker compose exec scheduler airflow dags unpause parte_falla
docker compose exec scheduler airflow dags trigger parte_falla
sleep 45
