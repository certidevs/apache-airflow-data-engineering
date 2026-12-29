# Lanzar un DAG con un mensaje

Lanza un DAG con cada mensaje que llega a un topic de Kafka, con un AssetWatcher. Qué pasa con los mensajes que llegan con el triggerer parado y con los repetidos.

- `Dockerfile`
- `compose.override.yaml`
- `dags/pedidos_kafka.py`
- `nuevos.jsonl`
- `pedidos.jsonl`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/05-eventos-externos
```
