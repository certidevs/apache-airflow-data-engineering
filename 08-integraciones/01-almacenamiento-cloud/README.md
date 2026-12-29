# Airflow con almacenamiento cloud S3 GCS y Azure Blob

Cuenta los pedidos de marzo en el disco y en un almacén S3 con el mismo código, espera a un fichero que aún no ha llegado y lee los errores de dirección y de cubo.

- `Dockerfile`
- `compose.override.yaml`
- `dags/almacenamiento_cloud.py`
- `dags/espera_pedidos_web.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 08-integraciones/01-almacenamiento-cloud
```
