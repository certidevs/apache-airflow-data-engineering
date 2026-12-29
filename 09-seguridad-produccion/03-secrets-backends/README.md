# Secrets backends en Apache Airflow

Guardar la conexión con la base de datos en HashiCorp Vault y quitarla de compose.yaml sin que las tareas dejen de conectarse. Comprobar el orden de búsqueda: almacén de secretos, variable de entorno y base de metadatos. Reconocer los fallos sin error de un Vault parado y de una ruta mal escrita. Cambiar una contraseña sin reiniciar y enmascarar valores en los registros.

- `compose.override.yaml`
- `dags/enmascarar.py`
- `dags/pedidos_en_base.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/03-secrets-backends
```
