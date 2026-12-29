# Providers cloud en Apache Airflow

Comprobar qué proveedores trae ya la imagen de Airflow y añadir uno que falta sin cambiar la versión de Airflow. Leer la página de un proveedor: sus operadores, la conexión que exigen, la versión mínima de Airflow y los cambios que rompen algo. Elegir entre los proveedores de AWS, Google y Azure por su paquete y su tipo de conexión.

- `Dockerfile`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 05-operadores/04-providers-cloud
```
