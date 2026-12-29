# Módulo 2. Instalación y entorno

Material de las cinco lecciones del módulo:

- [`01-docker-compose/`](01-docker-compose/): Airflow en Docker Compose, servicios, volúmenes y salud (`override-jwt.yaml`, `ordenes.sh`).
- [`02-instalacion-pip/`](02-instalacion-pip/): instalación con `uv` o `pip`, *constraints* y `airflow standalone` (`ordenes.sh`).
- [`03-configuracion/`](03-configuracion/): `airflow.cfg`, variables de entorno y precedencia (`dags/cierre_caja.py`, `override-*.yaml`, `ordenes.sh`).
- [`04-conexiones-variables/`](04-conexiones-variables/): conexiones, variables y por qué no leerlas en el nivel superior del DAG (`dags/*.py`, `ordenes.sh`).
- [`05-depurar-dag/`](05-depurar-dag/): localizar fallos de sintaxis, importación, ejecución y zonas horarias (`dags/*.py`, `ordenes.sh`).

Extras:

- [`chuleta.md`](chuleta.md): órdenes de terminal, variables de entorno y precedencia de configuración.
- [`practicas/`](practicas/): tres prácticas nuevas con sus comprobaciones y `soluciones/`.
