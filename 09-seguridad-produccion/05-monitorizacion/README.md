# Monitorización de Apache Airflow con Prometheus y Grafana

Vigilar Airflow desde fuera con /api/v2/monitor/health y medir cuánto se tarda en detectar un scheduler parado. Enviar las métricas por StatsD a statsd-exporter, Prometheus y Grafana. Provocar una cola y un fallo y reconocer qué métrica delata cada uno.

- `compose.override.yaml`
- `dags/parte_concurrente.py`
- `dags/parte_falla.py`
- `grafana/dashboards/brujula.json`
- `grafana/dashboards/paneles.yaml`
- `grafana/datasources/prometheus.yaml`
- `prometheus.yml`
- `vigilar.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/05-monitorizacion
```
