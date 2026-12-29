# Logging y almacenamiento de logs en Apache Airflow

Comprobar que el registro de una tarea se pierde al borrar el volumen local y conservarlo con remote logging hacia un almacén S3. Reconocer el fallo de una conexión mal puesta, que no detiene las tareas. Escribir registros con niveles y ensayar la limpieza de la base de metadatos con airflow db clean.

- `clave_mala.yaml`
- `compose.override.yaml`
- `dags/parte_con_avisos.py`
- `listar_bucket.py`
- `ver_registro.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/04-logging
```
