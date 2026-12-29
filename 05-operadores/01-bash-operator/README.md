# BashOperator en Apache Airflow

Lanzar con BashOperator y con @task.bash un programa de shell que ya existe, pasarle el día por una variable de entorno y recoger su última línea en la siguiente tarea. Reconocer los fallos que salen en verde: una tubería sin pipefail, un .sh sin espacio final y un lanzamiento sin fecha lógica.

- `dags/parte_bash.py`
- `dags/prueba_99.py`
- `dags/prueba_sin_espacio.py`
- `dags/resumen.sh`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 05-operadores/01-bash-operator
```
