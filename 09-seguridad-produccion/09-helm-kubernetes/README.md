# Airflow con Helm en Kubernetes

Instalar el chart oficial de Helm en un clúster local con kind, fijando la versión de Airflow y la imagen. Sacar la base de datos y las claves del fichero de valores, traer los DAG de un repositorio Git y leer helm template antes de instalar. Diagnosticar un pod que no arranca con kubectl describe y volver atrás con helm rollback.

- `postgres.yaml`
- `values.yaml`
- `ordenes.sh`: las órdenes de la lección, en orden
