# RBAC y control de acceso en Apache Airflow

Crear usuarios con el gestor simple de Airflow y comprobar qué puede hacer un viewer y un user. Cambiar al gestor FAB y crear usuarios y roles con la CLI. Dar a un equipo un rol que solo ve y lanza su DAG con access_control.

- `comprobar_acceso.sh`
- `dags/parte_ventas.py`
- `override-fab.yaml`
- `override.yaml`
- `quien_ve.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/02-rbac
```
