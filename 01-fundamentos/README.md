# Módulo 1. Fundamentos

Material de las cuatro lecciones del módulo:

- [`01-introduccion/`](01-introduccion/): qué es Airflow y qué gana frente a cron (`ordenes.sh`).
- [`02-primer-dag/`](02-primer-dag/): primer DAG con `@dag` y `@task`, más el fallo silencioso sin llamada final (`dags/mi_primer_dag.py`, `dags/sin_llamada.py`, `ordenes.sh`).
- [`03-dags-concepto/`](03-dags-concepto/): dependencias con `>>`, estados de ejecución y error de ciclo (`dags/recuento_diario.py`, `dags/ciclo.py`, `ordenes.sh`).
- [`04-arquitectura/`](04-arquitectura/): `api-server`, `scheduler`, `dag-processor`, `triggerer` y base de metadatos (`ordenes.sh`).

Extras:

- [`practicas/`](practicas/): tres prácticas nuevas con sus comprobaciones y `soluciones/`.
